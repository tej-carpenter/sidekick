from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text
from app.api import deps
from typing import Dict, Any

router = APIRouter()

@router.get("", response_model=Dict[str, Any])
async def get_diagnostics(
    db: AsyncSession = Depends(deps.get_db),
    # Require admin or just current user for now, assuming simple auth
    current_user = Depends(deps.get_current_user),
) -> Any:
    """Get system diagnostics for the Insight Engine."""
    
    # 1. Total Insights
    result_total = await db.execute(text("SELECT COUNT(*) FROM insights"))
    total_insights = result_total.scalar()
    
    # 2. Insights by Status
    result_status = await db.execute(text("SELECT status, COUNT(*) FROM insights GROUP BY status"))
    status_counts = {row[0]: row[1] for row in result_status}
    
    # 3. Insights by Source Type
    result_source = await db.execute(text("SELECT source_type, COUNT(*) FROM insights GROUP BY source_type"))
    source_counts = {row[0]: row[1] for row in result_source}
    
    return {
        "engine_status": "Operational",
        "total_insights_generated": total_insights,
        "status_distribution": status_counts,
        "source_distribution": source_counts,
        "event_triggers_active": True,
        "version": "2.0"
    }
