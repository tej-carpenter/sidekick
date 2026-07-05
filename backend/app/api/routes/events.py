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
