from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from uuid import UUID
from datetime import datetime

class UserBase(BaseModel):
    email: EmailStr
    name: str

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    name: Optional[str] = None
    department: Optional[str] = None
    semester: Optional[str] = None
    cgpa: Optional[float] = None
    interests: Optional[str] = None
    career_goal: Optional[str] = None

class UserInDBBase(UserBase):
    id: UUID
    department: Optional[str] = None
    semester: Optional[str] = None
    cgpa: Optional[float] = None
    interests: Optional[str] = None
    career_goal: Optional[str] = None
    google_calendar_connected: bool = False
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class User(UserInDBBase):
    pass

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenPayload(BaseModel):
    sub: Optional[str] = None
