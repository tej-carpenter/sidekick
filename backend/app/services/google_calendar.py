import datetime
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
import logging

logger = logging.getLogger(__name__)

class GoogleCalendarService:
    @staticmethod
    def _get_credentials(user):
        if not user.google_access_token or not user.google_refresh_token:
            return None
        
        from app.core.config import settings
        
        return Credentials(
            token=user.google_access_token,
            refresh_token=user.google_refresh_token,
            token_uri="https://oauth2.googleapis.com/token",
            client_id=settings.GOOGLE_CLIENT_ID,
            client_secret=settings.GOOGLE_CLIENT_SECRET,
        )
        
    @staticmethod
    async def create_event(user, title: str, description: str, start_time: str, end_time: str = None, recurrence: str = None):
        """
        Creates an event in the user's Google Calendar.
        start_time and end_time should be ISO format strings.
        If end_time is not provided, assumes a 1 hour event.
        recurrence should be an RRULE string (e.g. RRULE:FREQ=WEEKLY).
        """
        creds = GoogleCalendarService._get_credentials(user)
        if not creds:
            logger.warning(f"User {user.id} has no Google Calendar credentials linked.")
            return None
            
        try:
            # We use a synchronous client but run it fast, or we could run it in threadpool.
            # Google API client is sync by default.
            service = build("calendar", "v3", credentials=creds, cache_discovery=False)
            
            # Basic validation
            if not end_time:
                try:
                    start_dt = datetime.datetime.fromisoformat(start_time.replace('Z', '+00:00'))
                    end_dt = start_dt + datetime.timedelta(hours=1)
                    end_time = end_dt.isoformat()
                except Exception:
                    end_time = start_time
            
            event = {
                'summary': title,
                'description': description,
                'start': {
                    'dateTime': start_time,
                    'timeZone': 'UTC',
                },
                'end': {
                    'dateTime': end_time,
                    'timeZone': 'UTC',
                },
                'reminders': {
                    'useDefault': True,
                },
            }
            if recurrence:
                event['recurrence'] = [recurrence]
            
            # Execute calendar insertion
            created_event = service.events().insert(calendarId='primary', body=event).execute()
            logger.info(f"Successfully created Google Calendar event: {created_event.get('htmlLink')}")
            return created_event.get('htmlLink')
            
        except Exception as e:
            logger.exception(f"Failed to create Google Calendar event for User {user.id}: {e}")
            return None
