from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from app.api import deps
import traceback
import logging
import re
import json
import datetime

logger = logging.getLogger(__name__)
from app.db.models import User
from app.schemas.sidekick import ChatRequest, ChatResponse, Citation, ChatSessionResponse, ChatMessageResponse
from app.services.vector_store import VectorStoreService
from app.services.gemini_service import GeminiService

router = APIRouter()

from sqlalchemy.ext.asyncio import AsyncSession
from app.db.models import Roadmap, ChatSession, ChatMessage, Insight, Event
from app.api.routes.roadmaps import create_tasks_from_markdown, recalculate_roadmap_progress
from sqlalchemy.future import select
import google.api_core.exceptions

@router.get("/chat/sessions", response_model=List[ChatSessionResponse])
async def get_chat_sessions(
    current_user: User = Depends(deps.get_current_user),
    db: AsyncSession = Depends(deps.get_db),
) -> Any:
    result = await db.execute(
        select(ChatSession)
        .where(ChatSession.user_id == current_user.id)
        .order_by(ChatSession.updated_at.desc())
    )
    sessions = result.scalars().all()
    return sessions

@router.get("/chat/sessions/{session_id}", response_model=List[ChatMessageResponse])
async def get_chat_session_messages(
    session_id: str,
    current_user: User = Depends(deps.get_current_user),
    db: AsyncSession = Depends(deps.get_db),
) -> Any:
    result = await db.execute(
        select(ChatMessage)
        .where(ChatMessage.session_id == session_id)
        .order_by(ChatMessage.created_at.asc())
    )
    messages = result.scalars().all()
    return messages

@router.post("/chat", response_model=ChatResponse)
async def chat_with_sidekick(
    request: ChatRequest,
    current_user: User = Depends(deps.get_current_user),
    db: AsyncSession = Depends(deps.get_db),
) -> Any:
    """
    Chat with Sidekick with pipeline isolation and robust error handling.
    """
    logger.info(f"Received chat request from user {current_user.id}")
    
    # 0. Validate Request
    if not request.messages:
        logger.error("Chat request contains no messages.")
        raise HTTPException(status_code=400, detail="Message list cannot be empty.")
        
    user_profile = {
        "name": current_user.name,
        "department": current_user.department,
        "semester": current_user.semester,
        "cgpa": current_user.cgpa,
        "interests": current_user.interests,
        "career_goal": current_user.career_goal
    }
    
    last_message = request.messages[-1].content
    
    # 1. Detect Intent
    intent = None
    try:
        roadmap_keywords = ["roadmap", "study plan", "learning plan", "career plan", "pathway", "guide", "event"]
        if last_message.lower().strip() == "create a roadmap":
            intent = {"title": "My Personalized Roadmap"}
        elif any(keyword in last_message.lower() for keyword in roadmap_keywords):
            intent = await GeminiService.detect_roadmap_intent(last_message)
    except Exception as e:
        logger.exception(f"Pipeline Stage 1 Error: Intent detection failed: {e}")
        # Non-fatal, we can continue as a normal chat
        intent = None

    # Handle Roadmap Generation if Intent matched
    if intent and "title" in intent:
        title = intent["title"]
        try:
            content = await GeminiService.generate_roadmap(user_profile, custom_topic=title)
            db_roadmap = Roadmap(user_id=current_user.id, title=title, content=content)
            db.add(db_roadmap)
            await db.commit()
            await db.refresh(db_roadmap)
            
            await create_tasks_from_markdown(db, db_roadmap.id, content)
            await recalculate_roadmap_progress(db, db_roadmap.id)
            
            return ChatResponse(
                type="roadmap_redirect",
                answer="I have generated a roadmap for you!",
                citations=[],
                roadmap_id=str(db_roadmap.id),
                roadmap_title=title
            )
        except google.api_core.exceptions.ResourceExhausted as e:
            logger.warning(f"Gemini quota exceeded during roadmap generation: {e}")
            raise HTTPException(status_code=429, detail="AI quota exceeded. Please try again later.")
        except Exception as e:
            logger.exception(f"Pipeline Stage 1b Error: Roadmap generation/saving failed: {e}")
            raise HTTPException(status_code=500, detail="Failed to generate roadmap due to an internal error.")

    # 2. Retrieve Context (Vector DB, Insights, Roadmaps)
    context_chunks = []
    recent_insights = []
    try:
        context_chunks = VectorStoreService.search_context(str(current_user.id), last_message, n_results=5)
        logger.info(f"Retrieved {len(context_chunks)} chunks from ChromaDB")
    except Exception as e:
        logger.exception(f"Pipeline Stage 2 Error: Context retrieval failed: {e}")
        context_chunks = []

    try:
        result = await db.execute(
            select(Insight)
            .where(Insight.user_id == current_user.id, Insight.status != "COMPLETED")
            .order_by(Insight.created_at.desc())
            .limit(5)
        )
        insights_db = result.scalars().all()
        recent_insights = [{"title": i.title, "description": i.description} for i in insights_db]
    except Exception as e:
        logger.exception(f"Pipeline Stage 2 Error: Recent insights retrieval failed: {e}")

    try:
        roadmap_result = await db.execute(select(Roadmap).where(Roadmap.user_id == current_user.id))
        roadmaps_db = roadmap_result.scalars().all()
        if roadmaps_db:
            in_progress_roadmaps = [r for r in roadmaps_db if (r.progress_percentage or 0) < 100]
            active_roadmap = max(in_progress_roadmaps, key=lambda r: (r.progress_percentage or 0)) if in_progress_roadmaps else None

            roadmap_summary = "MY CURRENT ROADMAPS:\n"
            for r in roadmaps_db:
                status_text = " (CURRENTLY IN PROGRESS)" if active_roadmap and r.id == active_roadmap.id else ""
                roadmap_summary += f"- {r.title} ({r.progress_percentage}% complete){status_text}\n"
                
            context_chunks.append({
                "source": "Roadmaps Database",
                "page": "1",
                "text": roadmap_summary
            })
    except Exception as e:
        logger.exception(f"Pipeline Stage 2 Error: Roadmap context retrieval failed: {e}")

    # 3. Generate Gemini Response
    answer = ""
    try:
        messages_dict = [{"role": msg.role, "content": msg.content} for msg in request.messages]
        answer = await GeminiService.generate_chat_response(messages_dict, user_profile, context_chunks, recent_insights)
    except google.api_core.exceptions.ResourceExhausted as e:
        logger.warning(f"Gemini quota exceeded during chat: {e}")
        raise HTTPException(status_code=429, detail="AI quota exceeded. Please try again later.")
    except Exception as e:
        logger.exception(f"Pipeline Stage 3 Error: Gemini generation failed: {e}")
        raise HTTPException(status_code=500, detail="Failed to generate a response from the AI. Please check server logs.")

    if not answer:
        logger.error("Gemini returned an empty answer.")
        raise HTTPException(status_code=500, detail="AI response was empty.")

    # 4. Parse Response for Payloads
    try:
        payload_match = re.search(r'<INSIGHT_PAYLOAD>(.*?)</INSIGHT_PAYLOAD>', answer, re.DOTALL)
        if payload_match:
            payload_str = payload_match.group(1).strip()
            payload_data = json.loads(payload_str)
            new_insight = Insight(
                user_id=current_user.id,
                title=payload_data.get("title", "New Insight"),
                description=payload_data.get("description", ""),
                priority=payload_data.get("priority", "MEDIUM"),
                type="chat",
                source_type="SIDEKICK",
                source_id=str(current_user.id),
                action_type="navigate",
                action_payload=json.dumps({"endpoint": "/sidekick"})
            )
            db.add(new_insight)
            await db.commit()
            answer = re.sub(r'<INSIGHT_PAYLOAD>.*?</INSIGHT_PAYLOAD>', '', answer, flags=re.DOTALL).strip()
    except Exception as e:
        logger.exception(f"Pipeline Stage 4 Error: Insight payload parsing failed: {e}")

    try:
        event_match = re.search(r'<EVENT_PAYLOAD>(.*?)</EVENT_PAYLOAD>', answer, re.DOTALL)
        if event_match:
            event_str = event_match.group(1).strip()
            event_data = json.loads(event_str)
            new_event = Event(
                user_id=current_user.id,
                title=event_data.get("title", "New Event"),
                description=event_data.get("description", ""),
                event_date=event_data.get("date", "Upcoming"),
                source_type="CHAT",
                status=event_data.get("status", "Upcoming - Registered")
            )
            db.add(new_event)
            await db.commit()
            answer = re.sub(r'<EVENT_PAYLOAD>.*?</EVENT_PAYLOAD>', '', answer, flags=re.DOTALL).strip()
    except Exception as e:
        logger.exception(f"Pipeline Stage 4 Error: Event payload parsing failed: {e}")

    # 5. Database Persistence
    session_id = request.session_id
    try:
        if not session_id:
            title = last_message[:50] + ("..." if len(last_message) > 50 else "")
            new_session = ChatSession(user_id=current_user.id, title=title)
            db.add(new_session)
            await db.commit()
            await db.refresh(new_session)
            session_id = str(new_session.id)
        else:
            await db.execute(select(ChatSession).where(ChatSession.id == session_id).with_for_update())
            session_result = await db.execute(select(ChatSession).where(ChatSession.id == session_id))
            session_obj = session_result.scalars().first()
            if session_obj:
                session_obj.updated_at = datetime.datetime.utcnow()
                await db.commit()
                
        user_msg = ChatMessage(session_id=session_id, role="user", content=last_message)
        db.add(user_msg)
        assistant_msg = ChatMessage(session_id=session_id, role="assistant", content=answer)
        db.add(assistant_msg)
        await db.commit()
    except Exception as e:
        logger.exception(f"Pipeline Stage 5 Error: Chat persistence failed: {e}")
        # Note: We don't necessarily want to fail the request if saving history fails,
        # but returning a 500 might be appropriate if DB is down. Since the user sees the chat,
        # we can decide to let it pass or fail. We'll fail it cleanly.
        raise HTTPException(status_code=500, detail="Failed to save chat session history.")

    citations = [Citation(source=c["source"], page=c["page"], text_snippet=c["text"][:100] + "...") for c in context_chunks]
    
    logger.info(f"Successfully processed chat for session {session_id}")
    return ChatResponse(answer=answer, citations=citations, session_id=session_id)

