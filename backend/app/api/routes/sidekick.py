from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from app.api import deps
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
    Chat with Sidekick.
    """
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
    roadmap_keywords = ["roadmap", "study plan", "learning plan", "career plan", "pathway", "guide", "event"]
    intent = None
    if last_message.lower().strip() == "create a roadmap":
        intent = {"title": "My Personalized Roadmap"}
    elif any(keyword in last_message.lower() for keyword in roadmap_keywords):
        intent = await GeminiService.detect_roadmap_intent(last_message)

    if intent and "title" in intent:
        title = intent["title"]
        try:
            # Generate the roadmap content
            content = await GeminiService.generate_roadmap(user_profile, custom_topic=title)
            
            # Save to DB
            db_roadmap = Roadmap(
                user_id=current_user.id,
                title=title,
                content=content
            )
            db.add(db_roadmap)
            await db.commit()
            await db.refresh(db_roadmap)
            
            # Parse tasks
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
            print(f"Gemini quota exceeded: {e}")
            raise HTTPException(status_code=429, detail="AI quota exceeded. Please try again later.")
        except Exception as e:
            import traceback
            traceback.print_exc()
            raise HTTPException(status_code=500, detail="Failed to generate roadmap")

    # Retrieve context
    context_chunks = VectorStoreService.search_context(str(current_user.id), last_message, n_results=5)
    
    # Retrieve recent insights
    result = await db.execute(
        select(Insight)
        .where(Insight.user_id == current_user.id, Insight.status != "COMPLETED")
        .order_by(Insight.created_at.desc())
        .limit(5)
    )
    insights_db = result.scalars().all()
    recent_insights = [{"title": i.title, "description": i.description} for i in insights_db]
    
    # Retrieve roadmap context
    roadmap_result = await db.execute(
        select(Roadmap)
        .where(Roadmap.user_id == current_user.id)
    )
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
    
    # Generate response
    messages_dict = [{"role": msg.role, "content": msg.content} for msg in request.messages]
    try:
        answer = await GeminiService.generate_chat_response(messages_dict, user_profile, context_chunks, recent_insights)
        
        # Check for manual insight payload
        import re
        import json
        
        payload_match = re.search(r'<INSIGHT_PAYLOAD>(.*?)</INSIGHT_PAYLOAD>', answer, re.DOTALL)
        if payload_match:
            try:
                payload_str = payload_match.group(1).strip()
                payload_data = json.loads(payload_str)
                
                # Insert insight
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
                
                # Remove the payload from the answer
                answer = re.sub(r'<INSIGHT_PAYLOAD>.*?</INSIGHT_PAYLOAD>', '', answer, flags=re.DOTALL).strip()
            except Exception as e:
                print(f"Error parsing insight payload: {e}")

        # Check for event payload
        event_match = re.search(r'<EVENT_PAYLOAD>(.*?)</EVENT_PAYLOAD>', answer, re.DOTALL)
        if event_match:
            try:
                event_str = event_match.group(1).strip()
                event_data = json.loads(event_str)
                
                # Insert event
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
                
                # Remove the payload from the answer
                answer = re.sub(r'<EVENT_PAYLOAD>.*?</EVENT_PAYLOAD>', '', answer, flags=re.DOTALL).strip()
            except Exception as e:
                print(f"Error parsing event payload: {e}")
                
    except google.api_core.exceptions.ResourceExhausted as e:
        raise HTTPException(status_code=429, detail="AI quota exceeded. Please try again later.")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    # Prepare citations
    citations = []
    for chunk in context_chunks:
        citations.append(Citation(
            source=chunk["source"],
            page=chunk["page"],
            text_snippet=chunk["text"][:100] + "..."
        ))
        
    # --- CHAT PERSISTENCE ---
    session_id = request.session_id
    if not session_id:
        # Create a new session
        title = last_message[:50] + ("..." if len(last_message) > 50 else "")
        new_session = ChatSession(user_id=current_user.id, title=title)
        db.add(new_session)
        await db.commit()
        await db.refresh(new_session)
        session_id = str(new_session.id)
    else:
        # Update updated_at
        import datetime
        await db.execute(
            select(ChatSession).where(ChatSession.id == session_id).with_for_update()
        )
        session_result = await db.execute(select(ChatSession).where(ChatSession.id == session_id))
        session_obj = session_result.scalars().first()
        if session_obj:
            session_obj.updated_at = datetime.datetime.utcnow()
            await db.commit()
            
    # Save User Message
    user_msg = ChatMessage(session_id=session_id, role="user", content=last_message)
    db.add(user_msg)
    # Save Assistant Message
    assistant_msg = ChatMessage(session_id=session_id, role="assistant", content=answer)
    db.add(assistant_msg)
    await db.commit()
    # -------------------------
        
    return ChatResponse(answer=answer, citations=citations, session_id=session_id)
