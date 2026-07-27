from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from uuid import UUID

class EventBase(BaseModel):
    title: str
    description: Optional[str] = None
    event_date: str
    source_type: str
    status: str = "Upcoming - Registered"
    recurrence: Optional[str] = None
    is_synced: bool = False

class EventCreate(EventBase):
    pass

class EventResponse(EventBase):
    id: UUID
    user_id: UUID
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
