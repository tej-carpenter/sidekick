from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
import uuid

from app.api import deps
from app.db.models import User, Insight
from app.schemas.insight import Insight as InsightSchema, InsightUpdate

router = APIRouter()

@router.get("", response_model=List[InsightSchema])
async def list_insights(
    db: AsyncSession = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """List active insights for the user, ordered by priority and date."""
    # Custom sorting: HIGH > MEDIUM > LOW
    # This might be tricky in pure SQLAlchemy without raw SQL cases, 
    # but we can sort in Python or simple order_by if we map enum.
    # For simplicity, fetch all non-dismissed, non-completed and sort in Python
    result = await db.execute(
        select(Insight)
        .where(Insight.user_id == current_user.id)
        .where(Insight.status.in_(["NEW", "VIEWED"]))
        .order_by(Insight.created_at.desc())
    )
    insights = result.scalars().all()
    
    priority_map = {"HIGH": 3, "MEDIUM": 2, "LOW": 1}
    insights.sort(key=lambda x: priority_map.get(x.priority, 0), reverse=True)
    
    return insights[:5] # Return top 5

@router.get("/unnotified", response_model=List[InsightSchema])
async def get_unnotified_insights(
    db: AsyncSession = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Fetch insights that haven't been notified yet and mark them as notified."""
    result = await db.execute(
        select(Insight)
        .where(Insight.user_id == current_user.id)
        .where(Insight.is_notified == False)
        .order_by(Insight.created_at.asc())
    )
    unnotified = result.scalars().all()
    
    if unnotified:
        for insight in unnotified:
            insight.is_notified = True
        await db.commit()
        
    return unnotified

@router.put("/{id}", response_model=InsightSchema)
async def update_insight(
    id: uuid.UUID,
    req: InsightUpdate,
    db: AsyncSession = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update insight status."""
    result = await db.execute(select(Insight).where(Insight.id == id, Insight.user_id == current_user.id))
    insight = result.scalars().first()
    if not insight:
        raise HTTPException(status_code=404, detail="Insight not found")
        
    insight.status = req.status
    await db.commit()
    await db.refresh(insight)
    return insight
