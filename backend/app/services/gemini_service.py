import google.generativeai as genai
from app.core.config import settings
import json
import traceback
import google.api_core.exceptions

import logging

logger = logging.getLogger(__name__)
genai.configure(api_key=settings.GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-2.5-flash')

class GeminiService:
    @staticmethod
    async def generate_chat_response(messages: list[dict], user_profile: dict, context_chunks: list[dict], recent_insights: list[dict] = None) -> str:
        """Generate a chat response using RAG context and recent insights."""
        
        # Build prompt
        system_prompt = f"""
You are Sidekick, a highly intelligent and personalized Academic Advisor.
You are helping a student with the following profile:
- Name: {user_profile.get('name', 'Student')}
- Department: {user_profile.get('department', 'Not specified')}
- Semester: {user_profile.get('semester', 'Not specified')}
- CGPA: {user_profile.get('cgpa', 'Not specified')}
- Interests: {user_profile.get('interests', 'Not specified')}
- Career Goal: {user_profile.get('career_goal', 'Not specified')}
"""
        if recent_insights:
            system_prompt += "\nRECENT SYSTEM INSIGHTS FOR THIS USER:\n"
            for insight in recent_insights:
                system_prompt += f"- {insight['title']}: {insight['description']}\n"
                
        system_prompt += """
CRITICAL INSTRUCTION:
You MUST answer the user's questions based primarily on the provided CONTEXT from their uploaded documents.
If the context contains the answer, you MUST cite the specific [Source X] in your response.
If the answer is NOT in the context, clearly state "I do not have that information in your uploaded documents," but then provide general academic advice based on their profile.
Do NOT make up information about schedules, syllabuses, or specific academic rules that aren't in the context.

MANUAL INSIGHT GENERATION:
- If you identify an action the user should take or a key insight, you MAY optionally output a JSON payload to save it to their Insights Dashboard. To do this, include the following block exactly once in your response:
<INSIGHT_PAYLOAD>
{{"title": "Short Title", "description": "Details", "priority": "HIGH|MEDIUM|LOW"}}
</INSIGHT_PAYLOAD>

- If the user mentions a specific upcoming event, deadline, or exam date, you MUST optionally output a JSON payload to save it to their Events Tracker. To do this, include the following block exactly once in your response:
<EVENT_PAYLOAD>
{{"title": "Short Event Title", "date": "Date mentioned", "description": "Event details", "status": "Upcoming - Registered"}}
</EVENT_PAYLOAD>

Be conversational, concise, and helpful.

CONTEXT:
"""
        for i, chunk in enumerate(context_chunks):
            system_prompt += f"\n[Source {i+1}: {chunk['source']} - Page {chunk['page']}]\n{chunk['text']}\n"
            
        system_prompt += "\n\nAnswer the user's last question based on the conversation history."

        chat_model = genai.GenerativeModel(
            model_name='gemini-2.5-flash',
            system_instruction=system_prompt
        )

        # Convert messages to Gemini format and ensure alternating roles
        gemini_messages = []
        for msg in messages:
            role = "model" if msg["role"] == "assistant" else "user"
            
            # Skip leading model messages if the conversation is empty
            if not gemini_messages and role == "model":
                continue
                
            # If the last message was the same role, append to its parts
            if gemini_messages and gemini_messages[-1]["role"] == role:
                gemini_messages[-1]["parts"].append("\n\n" + msg["content"])
            else:
                gemini_messages.append({"role": role, "parts": [msg["content"]]})

        try:
            logger.info(f"Sending {len(gemini_messages)} messages to Gemini. Prompt size approx {len(system_prompt)} chars.")
            response = await chat_model.generate_content_async(gemini_messages)
            try:
                return response.text
            except ValueError as ve:
                logger.error(f"Gemini response text extraction failed (possibly blocked by safety settings): {ve}")
                logger.error(f"Response candidates: {response.candidates}")
                return "I'm sorry, but I cannot generate a response for that request due to safety restrictions."
        except google.api_core.exceptions.ResourceExhausted as e:
            logger.warning(f"Gemini quota exceeded: {e}")
            raise e
        except Exception as e:
            logger.exception(f"Exception during Gemini generate_chat_response: {e}")
            raise

    @staticmethod
    async def detect_roadmap_intent(message: str) -> dict | None:
        """Check if the user is asking for a roadmap."""
        prompt = f"""
Determine if the following user message is requesting a roadmap, study plan, learning plan, or career plan.
If it IS, respond with a JSON object containing the suggested title of the roadmap.
If it is NOT, respond with {{"title": "NONE"}}.

Message: "{message}"

JSON format:
{{"title": "Suggested Roadmap Title"}}
"""
        response = await model.generate_content_async(
            prompt,
            generation_config={"response_mime_type": "application/json"}
        )
        text = response.text.strip()
        print(f"RAW INTENT TEXT: {text}")
        try:
            data = json.loads(text)
            if "title" in data and str(data["title"]).upper() != "NONE":
                return data
            return None
        except Exception as e:
            logger.error(f"INTENT PARSE ERROR: {e}")
            return None

    @staticmethod
    async def generate_roadmap(user_profile: dict, custom_topic: str = None) -> str:
        topic_str = f"Topic: {custom_topic}" if custom_topic else ""
        prompt = f"""
Generate a detailed, step-by-step academic and career roadmap for the following student.
You MUST output the response in strictly formatted Markdown.

- Name: {user_profile.get('name', 'Student')}
- Department: {user_profile.get('department')}
- Semester: {user_profile.get('semester')}
- CGPA: {user_profile.get('cgpa')}
- Interests: {user_profile.get('interests')}
- Career Goal: {user_profile.get('career_goal')}
{topic_str}

Your response MUST follow this exact structure, using Markdown headings and task checklists. DO NOT use free-form text outside of headings and checklists.

# [Roadmap Title]

## [Phase 1 Name]

### [Topic 1]
* [ ] [Task 1]
* [ ] [Task 2]
* [ ] [Task 3]

### [Topic 2]
* [ ] [Task 4]

## [Phase 2 Name]

### [Topic 3]
* [ ] [Task 5]

Generate clean markdown every time. No free-form text paragraphs.
"""
        response = await model.generate_content_async(prompt)
        return response.text

    @staticmethod
    async def classify_document(text_content: str) -> str:
        prompt = f"""
Classify the following document content into exactly one of these categories:
- Syllabus
- Exam Schedule
- Notification
- Timetable
- Placement Notice
- Circular
- Assignment
- Academic Regulation
- Unknown

Respond with ONLY the category name, nothing else.

Document Content (first 2000 chars):
{text_content[:2000]}
"""
        try:
            response = await model.generate_content_async(prompt)
            cat = response.text.strip()
            print(f"DEBUG CLASSIFY: {cat}")
            valid_cats = ["Syllabus", "Exam Schedule", "Notification", "Timetable", "Placement Notice", "Circular", "Assignment", "Academic Regulation", "Unknown"]
            
            # Case-insensitive substring match
            for valid_cat in valid_cats:
                if valid_cat.lower() in cat.lower():
                    return valid_cat
            # Fallback for timetable
            if "time" in cat.lower() and "table" in cat.lower():
                return "Timetable"
            if "schedule" in cat.lower() and "exam" not in cat.lower():
                return "Timetable"
                
            return "Unknown"
        except Exception as e:
            logger.error(f"Classification failed: {e}")
            return "Unknown"

    @staticmethod
    async def extract_document_insights(classification: str, text_content: str, user_profile: dict) -> dict | None:
        """Extract insights and return action data based on document classification."""
        prompt = ""
        
        if classification == "Syllabus":
            prompt = f"""
Analyze this syllabus and extract the subjects/courses mentioned.
Return ONLY a valid JSON object. Do not include markdown code blocks.
Format:
{{"subjects": ["Subject 1", "Subject 2"]}}
Syllabus content: {text_content[:3000]}
"""
        elif classification == "Placement Notice":
            prompt = f"""
Analyze this placement notice against the student's profile.
Student Profile:
- Name: {user_profile.get('name')}
- Department: {user_profile.get('department')}
- CGPA: {user_profile.get('cgpa')}
- Skills/Interests: {user_profile.get('interests')}

Notice Content: {text_content[:3000]}

Extract the required skills, minimum CGPA, and determine if the student has skill gaps or eligibility gaps (based on CGPA or department).
Return ONLY a valid JSON object. Do not include markdown code blocks.
Format:
{{"required_skills": ["Skill 1"], "skill_gaps": ["Missing Skill"], "eligible": true, "eligibility_reason": "Meets CGPA and department criteria"}}
"""
        elif classification == "Exam Schedule":
            prompt = f"""
Analyze this exam schedule. Extract the subjects and dates.
Return ONLY a valid JSON object. Do not include markdown code blocks.
Format:
{{"exams": [{{"subject": "Math", "date": "2024-05-10"}}]}}
Schedule Content: {text_content[:3000]}
"""
        else:
            return None

        try:
            response = await model.generate_content_async(prompt)
            text = response.text.strip().replace("```json", "").replace("```", "").strip()
            return json.loads(text)
        except:
            return None

    @staticmethod
    async def extract_document_events(text_content: str) -> list[dict]:
        """Extract all events (past and future) from the document."""
        import datetime
        current_date = datetime.datetime.now().strftime("%Y-%m-%d")
        prompt = f"""
Extract ONLY genuine dates, deadlines, exams, competitions, or schedules mentioned in this document.
DO NOT extract normal text, generic phrases, or things that are not actual events.

Today's date is: {current_date}

If the document is a class timetable, extract the regular classes as weekly recurring events.
Use the `recurrence` field with a valid iCalendar RRULE for repeating events (e.g., "RRULE:FREQ=WEEKLY;BYDAY=MO,WE" for Monday/Wednesday classes, or "RRULE:FREQ=WEEKLY" for weekly).
If it's a one-time event, DO NOT include the `recurrence` field.

Classify the status STRICTLY based on the event date compared to today's date ({current_date}):
- If the event date is in the future (> {current_date}) OR if it is a recurring event (like a timetable class), status MUST be "Upcoming - Registered".
- If the event date is currently happening (== {current_date}), status MUST be "Ongoing - Registered".
- If the event date is in the past (< {current_date}), status MUST be "Completed - Attended".

Return ONLY a valid JSON object containing a list of events. Do not include markdown code blocks.
Format:
{{
  "events": [
    {{
      "title": "Machine Learning Class",
      "date": "2024-08-01",
      "description": "Room 402, 10:00 AM",
      "status": "Upcoming - Registered",
      "recurrence": "RRULE:FREQ=WEEKLY;BYDAY=TU,TH"
    }},
    {{
      "title": "Midterm Exam",
      "date": "2023-10-15",
      "description": "Math 101 Midterm",
      "status": "Completed - Attended"
    }}
  ]
}}

Document Content:
{text_content[:4000]}
"""
        try:
            response = await model.generate_content_async(prompt)
            text = response.text.strip().replace("```json", "").replace("```", "").strip()
            data = json.loads(text)
            return data.get("events", [])
        except:
            return []
