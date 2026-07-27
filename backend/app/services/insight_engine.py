import json
import uuid
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.models import User, Insight, Document, Roadmap
from app.services.gemini_service import GeminiService

class InsightEngine:
    @staticmethod
    async def handle_document_upload(db: AsyncSession, document: Document, text_content: str, user: User):
        """Classify document and generate relevant insights/actions."""
        classification = await GeminiService.classify_document(text_content)
        document.classification = classification
        db.add(document)
        await db.commit()

        user_profile = {
            "name": user.name,
            "department": user.department,
            "cgpa": user.cgpa,
            "interests": user.interests
        }

        # 1. Extract explicit events/dates
        from app.db.models import Event
        from app.services.google_calendar import GoogleCalendarService
        
        events_data = await GeminiService.extract_document_events(text_content)
        if events_data:
            for ev in events_data:
                db_event = Event(
                    user_id=user.id,
                    title=ev.get("title", "Document Event"),
                    description=ev.get("description", ""),
                    event_date=ev.get("date", "Unknown Date"),
                    source_type="DOCUMENT",
                    status=ev.get("status", "Upcoming - Registered"),
                    recurrence=ev.get("recurrence", None),
                    is_synced=False
                )
                db.add(db_event)
            await db.commit()

        # 2. Extract general insights and actions
        action_data = await GeminiService.extract_document_insights(classification, text_content, user_profile)
        
        if classification == "Syllabus" and action_data and "subjects" in action_data:
            subjects = action_data["subjects"]
            if subjects:
                insight = Insight(
                    user_id=user.id,
                    title="New Syllabus Detected",
                    description=f"I found {len(subjects)} subjects in your syllabus. Would you like me to generate learning roadmaps for them? (e.g. {', '.join(subjects[:2])})",
                    priority="HIGH",
                    type="document",
                    source_type="DOCUMENT",
                    source_id=str(document.id),
                    action_type="api_call",
                    action_payload=json.dumps({"action": "generate_roadmaps", "subjects": subjects})
                )
                db.add(insight)
                
        elif classification == "Placement Notice" and action_data:
            skill_gaps = action_data.get("skill_gaps", [])
            eligible = action_data.get("eligible", True)
            eligibility_reason = action_data.get("eligibility_reason", "")
            
            # 1. Eligibility Insight
            insight_title = "Placement Eligible!" if eligible else "Placement Not Eligible"
            insight_desc = eligibility_reason if eligibility_reason else ("You meet the criteria." if eligible else "You do not meet the minimum criteria.")
            
            insight1 = Insight(
                user_id=user.id,
                title=insight_title,
                description=insight_desc,
                priority="HIGH" if not eligible else "MEDIUM",
                type="document",
                source_type="DOCUMENT",
                source_id=str(document.id),
                action_type="navigate",
                action_payload=json.dumps({"action": "view_document", "document_id": str(document.id)})
            )
            db.add(insight1)

            # 2. Skill Gap Insight
            if skill_gaps:
                insight2 = Insight(
                    user_id=user.id,
                    title="Placement Notice: Skill Gaps Detected",
                    description=f"You are missing some skills required for this notice: {', '.join(skill_gaps)}.",
                    priority="HIGH",
                    type="document",
                    source_type="DOCUMENT",
                    source_id=str(document.id),
                    action_type="api_call",
                    action_payload=json.dumps({"action": "generate_roadmap", "topic": skill_gaps[0] if skill_gaps else "Skills"})
                )
                db.add(insight2)
                
        elif classification == "Exam Schedule" and action_data:
            exams = action_data.get("exams", [])
            if exams:
                insight = Insight(
                    user_id=user.id,
                    title="Exam Schedule Uploaded",
                    description=f"Detected {len(exams)} upcoming exams. Ensure your Sidekick is updated.",
                    priority="HIGH",
                    type="document",
                    source_type="DOCUMENT",
                    source_id=str(document.id),
                    action_type="navigate",
                    action_payload=json.dumps({"action": "view_document", "document_id": str(document.id)})
                )
                db.add(insight)

        await db.commit()
