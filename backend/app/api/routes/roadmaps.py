from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload
import uuid

from app.api import deps
from app.db.models import User, Roadmap, RoadmapTask
from app.schemas.sidekick import Roadmap as RoadmapSchema, RoadmapCreate, RoadmapTaskResponse, RoadmapTaskToggle
from app.services.gemini_service import GeminiService
from app.services.insight_engine import InsightEngine
from pydantic import BaseModel

class RoadmapRename(BaseModel):
    title: str

router = APIRouter()

import re

async def create_tasks_from_markdown(db: AsyncSession, roadmap_id: uuid.UUID, content: str):
    lines = content.split('\n')
    current_phase_id = None
    current_topic_id = None
    order_idx = 0
    
    for line in lines:
        line_clean = line.strip()
        if line_clean.startswith('## '):
            title = line_clean[3:].strip()
            task = RoadmapTask(roadmap_id=roadmap_id, title=title, order_index=order_idx)
            db.add(task)
            await db.flush()
            current_phase_id = task.id
            current_topic_id = None
            order_idx += 1
        elif line_clean.startswith('### '):
            title = line_clean[4:].strip()
            task = RoadmapTask(roadmap_id=roadmap_id, parent_task_id=current_phase_id, title=title, order_index=order_idx)
            db.add(task)
            await db.flush()
            current_topic_id = task.id
            order_idx += 1
        else:
            match = re.match(r'^[-*]\s+\[\s*\]\s+(.*)', line_clean)
            if match:
                title = match.group(1).strip()
                parent = current_topic_id if current_topic_id else current_phase_id
                task = RoadmapTask(roadmap_id=roadmap_id, parent_task_id=parent, title=title, order_index=order_idx)
                db.add(task)
                order_idx += 1

    await db.commit()

async def recalculate_roadmap_progress(db: AsyncSession, roadmap_id: uuid.UUID):
    result = await db.execute(select(RoadmapTask).where(RoadmapTask.roadmap_id == roadmap_id))
    tasks = result.scalars().all()
    
    tasks_by_parent = {}
    tasks_by_id = {}
    for t in tasks:
        tasks_by_id[t.id] = t
        pid = t.parent_task_id
        if pid not in tasks_by_parent:
            tasks_by_parent[pid] = []
        tasks_by_parent[pid].append(t)
        
    changed = True
    while changed:
        changed = False
        for pid, children in tasks_by_parent.items():
            if pid is not None and pid in tasks_by_id:
                parent = tasks_by_id[pid]
                all_complete = all(c.completed for c in children) if children else False
                if parent.completed != all_complete:
                    parent.completed = all_complete
                    changed = True
                    
    leaf_tasks = [t for t in tasks if t.id not in tasks_by_parent]
    if leaf_tasks:
        completed_leaves = sum(1 for t in leaf_tasks if t.completed)
        progress = (completed_leaves / len(leaf_tasks)) * 100
    else:
        progress = 0.0
        
    result = await db.execute(select(Roadmap).where(Roadmap.id == roadmap_id))
    roadmap = result.scalars().first()
    
    triggered_completion = False
    if roadmap:
        old_progress = roadmap.progress_percentage
        roadmap.progress_percentage = round(progress, 2)
        if old_progress < 100.0 and roadmap.progress_percentage >= 100.0:
            triggered_completion = True
            
    await db.commit()
    
    if triggered_completion and roadmap:
        pass # Now handled by PostgreSQL trigger


@router.post("/generate", response_model=RoadmapSchema)
async def generate_roadmap(
    req: RoadmapCreate,
    db: AsyncSession = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Generate an academic roadmap.
    """
    user_profile = {
        "name": current_user.name,
        "department": current_user.department,
        "semester": current_user.semester,
        "cgpa": current_user.cgpa,
        "interests": current_user.interests,
        "career_goal": current_user.career_goal
    }
    
    content = await GeminiService.generate_roadmap(user_profile)
    
    db_roadmap = Roadmap(
        user_id=current_user.id,
        title=req.title,
        content=content
    )
    db.add(db_roadmap)
    await db.commit()
    await db.refresh(db_roadmap)
    
    await create_tasks_from_markdown(db, db_roadmap.id, content)
    await recalculate_roadmap_progress(db, db_roadmap.id)
    
    # Reload with tasks
    result = await db.execute(
        select(Roadmap).options(selectinload(Roadmap.tasks)).where(Roadmap.id == db_roadmap.id)
    )
    return result.scalars().first()

@router.get("", response_model=List[RoadmapSchema])
async def list_roadmaps(
    db: AsyncSession = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    result = await db.execute(
        select(Roadmap)
        .options(selectinload(Roadmap.tasks))
        .where(Roadmap.user_id == current_user.id)
        .order_by(Roadmap.created_at.desc())
    )
    return result.scalars().all()

@router.get("/{id}", response_model=RoadmapSchema)
async def get_roadmap(
    id: uuid.UUID,
    db: AsyncSession = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    result = await db.execute(
        select(Roadmap)
        .options(selectinload(Roadmap.tasks))
        .where(Roadmap.id == id, Roadmap.user_id == current_user.id)
    )
    roadmap = result.scalars().first()
    if not roadmap:
        raise HTTPException(status_code=404, detail="Roadmap not found")
    return roadmap

@router.put("/{id}/tasks/{task_id}", response_model=RoadmapTaskResponse)
async def toggle_task(
    id: uuid.UUID,
    task_id: uuid.UUID,
    req: RoadmapTaskToggle,
    db: AsyncSession = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    # Verify roadmap belongs to user
    roadmap_result = await db.execute(
        select(Roadmap).where(Roadmap.id == id, Roadmap.user_id == current_user.id)
    )
    roadmap = roadmap_result.scalars().first()
    if not roadmap:
        raise HTTPException(status_code=404, detail="Roadmap not found")
        
    # Get all tasks for this roadmap
    all_tasks_result = await db.execute(
        select(RoadmapTask).where(RoadmapTask.roadmap_id == id)
    )
    all_tasks = all_tasks_result.scalars().all()
    
    task = next((t for t in all_tasks if t.id == task_id), None)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
        
    task.completed = req.completed
    
    # Recursively toggle children
    def toggle_children(parent_id: uuid.UUID, completed: bool):
        for t in all_tasks:
            if t.parent_task_id == parent_id:
                t.completed = completed
                toggle_children(t.id, completed)
                
    toggle_children(task.id, req.completed)
    
    await db.commit()
    
    # Recalculate everything
    await recalculate_roadmap_progress(db, id)
    
    return task

@router.delete("/{id}")
async def delete_roadmap(
    id: uuid.UUID,
    db: AsyncSession = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a roadmap."""
    result = await db.execute(
        select(Roadmap).where(Roadmap.id == id, Roadmap.user_id == current_user.id)
    )
    roadmap = result.scalars().first()
    if not roadmap:
        raise HTTPException(status_code=404, detail="Roadmap not found")
        
    await db.delete(roadmap)
    await db.commit()
    return {"message": "Roadmap deleted successfully"}

@router.put("/{id}/rename", response_model=RoadmapSchema)
async def rename_roadmap(
    id: uuid.UUID,
    req: RoadmapRename,
    db: AsyncSession = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Rename a roadmap."""
    result = await db.execute(
        select(Roadmap).where(Roadmap.id == id, Roadmap.user_id == current_user.id)
    )
    roadmap = result.scalars().first()
    if not roadmap:
        raise HTTPException(status_code=404, detail="Roadmap not found")
        
    roadmap.title = req.title
    await db.commit()
    await db.refresh(roadmap)
    
    # Reload with tasks
    result = await db.execute(
        select(Roadmap).options(selectinload(Roadmap.tasks)).where(Roadmap.id == id)
    )
    return result.scalars().first()
