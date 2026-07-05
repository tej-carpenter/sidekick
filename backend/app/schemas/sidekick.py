from pydantic import BaseModel
from typing import List, Optional
from uuid import UUID
from datetime import datetime

class ChatMessage(BaseModel):
    role: str # 'user' or 'assistant'
    content: str

class ChatMessageResponse(ChatMessage):
    id: UUID
    session_id: UUID
    created_at: datetime
    
    class Config:
        from_attributes = True

class ChatSessionResponse(BaseModel):
    id: UUID
    user_id: UUID
    title: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class ChatRequest(BaseModel):
    messages: List[ChatMessage]
    session_id: Optional[str] = None
    
class Citation(BaseModel):
    source: str
    page: Optional[str] = None
    text_snippet: str

class ChatResponse(BaseModel):
    type: str = "chat" # 'chat' or 'roadmap_redirect'
    answer: str
    citations: List[Citation]
    roadmap_id: Optional[str] = None
    roadmap_title: Optional[str] = None
    session_id: Optional[str] = None

class RoadmapTaskBase(BaseModel):
    title: str
    completed: bool = False
    order_index: int = 0

class RoadmapTaskResponse(RoadmapTaskBase):
    id: UUID
    roadmap_id: UUID
    parent_task_id: Optional[UUID] = None

    class Config:
        from_attributes = True

class RoadmapTaskToggle(BaseModel):
    completed: bool

from pydantic import field_validator

class RoadmapBase(BaseModel):
    title: str
    content: str
    progress_percentage: Optional[float] = 0.0

    @field_validator('progress_percentage', mode='before')
    def set_progress_percentage(cls, v):
        return v if v is not None else 0.0

class RoadmapCreate(RoadmapBase):
    pass

class Roadmap(RoadmapBase):
    id: UUID
    user_id: UUID
    created_at: datetime
    updated_at: Optional[datetime] = None
    tasks: List[RoadmapTaskResponse] = []

    @field_validator('updated_at', mode='before')
    def set_updated_at(cls, v, info):
        return v if v is not None else info.data.get('created_at', datetime.utcnow())

    class Config:
        from_attributes = True

class RecommendationBase(BaseModel):
    topic: str
    content: str

class RecommendationCreate(RecommendationBase):
    pass

class Recommendation(RecommendationBase):
    id: UUID
    user_id: UUID
    created_at: datetime

    class Config:
        from_attributes = True
