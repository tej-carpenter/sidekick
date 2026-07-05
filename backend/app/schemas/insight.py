from typing import Optional, Dict, Any
from pydantic import BaseModel
import uuid
from datetime import datetime

class InsightBase(BaseModel):
    title: str
    description: str
    priority: str
    type: str
    status: str = "NEW"
    source_type: str = "SYSTEM"
    source_id: Optional[str] = None
    action_type: Optional[str] = None
    action_payload: Optional[str] = None

class InsightCreate(InsightBase):
    pass

class InsightUpdate(BaseModel):
    status: str

class Insight(InsightBase):
    id: uuid.UUID
    user_id: uuid.UUID
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True
