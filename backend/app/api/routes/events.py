from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from uuid import UUID

from app.api import deps
from app.db.models import User, Event
from app.schemas.event import EventResponse

router = APIRouter()

@router.get("", response_model=List[EventResponse])
async def list_events(
    db: AsyncSession = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Retrieve user events, ordered by created_at.
    """
    result = await db.execute(
        select(Event)
        .where(Event.user_id == current_user.id)
        .order_by(Event.created_at.desc())
    )
    return result.scalars().all()

@router.delete("/{id}")
async def delete_event(
    id: UUID,
    db: AsyncSession = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Delete an event.
    """
    result = await db.execute(
        select(Event).where(Event.id == id, Event.user_id == current_user.id)
    )
    event = result.scalars().first()
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")
        
    await db.delete(event)
    await db.commit()
    return {"message": "Event deleted successfully"}

@router.post("/{id}/sync-calendar")
async def sync_event_to_calendar(
    id: UUID,
    db: AsyncSession = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Sync a specific event to Google Calendar.
    """
    if not current_user.google_calendar_connected:
        raise HTTPException(status_code=400, detail="Google Calendar is not connected")
        
    result = await db.execute(
        select(Event).where(Event.id == id, Event.user_id == current_user.id)
    )
    event = result.scalars().first()
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")
        
    if event.is_synced:
        raise HTTPException(status_code=400, detail="Event is already synced")

    from app.services.google_calendar import GoogleCalendarService
    
    date_str = event.event_date
    if date_str and date_str != "Unknown Date":
        if len(date_str) == 10:  # e.g. YYYY-MM-DD
            date_str = f"{date_str}T09:00:00Z" # Default to 9am
            
        link = await GoogleCalendarService.create_event(
            user=current_user,
            title=f"[Sidekick] {event.title}",
            description=event.description or "",
            start_time=date_str,
            recurrence=event.recurrence
        )
        
        if link:
            event.is_synced = True
            await db.commit()
            return {"message": "Event synced successfully", "link": link}
        else:
            raise HTTPException(status_code=500, detail="Failed to sync event to Google Calendar")
    else:
        raise HTTPException(status_code=400, detail="Event does not have a valid date to sync")
