from pydantic import BaseModel
from typing import List, Optional
from uuid import UUID
from datetime import datetime

class DocumentBase(BaseModel):
    filename: str
    file_type: str

class DocumentCreate(DocumentBase):
    storage_path: str

class DocumentInDBBase(DocumentBase):
    id: UUID
    user_id: UUID
    storage_path: str
    created_at: datetime

    class Config:
        from_attributes = True

class Document(DocumentInDBBase):
    pass
