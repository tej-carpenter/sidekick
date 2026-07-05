from typing import Any
from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.ext.asyncio import AsyncSession
from app.api import deps
from app.db.models import User
from app.schemas.user import User as UserSchema, UserUpdate
from app.services.insight_engine import InsightEngine

router = APIRouter()

@router.get("/profile", response_model=UserSchema)
async def get_profile(
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Get user profile.
    """
    return current_user

@router.put("/profile", response_model=UserSchema)
async def update_profile(
    *,
    db: AsyncSession = Depends(deps.get_db),
    profile_in: UserUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Update user profile.
    """
    update_data = profile_in.model_dump(exclude_unset=True)
    
    for field, value in update_data.items():
        setattr(current_user, field, value)
        
    db.add(current_user)
    await db.commit()
    await db.refresh(current_user)
    
    return current_user
