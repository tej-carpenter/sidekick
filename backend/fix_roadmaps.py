import asyncio
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.future import select
from app.db.models import Roadmap, RoadmapTask
from app.api.routes.roadmaps import create_tasks_from_markdown

async def fix_roadmaps():
    engine = create_async_engine('postgresql+asyncpg://postgres.zvxbefqrvatdasvrpnhe:aZxJGnuRPuXXvKFf@aws-1-ap-southeast-1.pooler.supabase.com:5432/postgres')
    async with AsyncSession(engine, expire_on_commit=False) as db:
        result = await db.execute(select(Roadmap))
        roadmaps = result.scalars().all()
        for roadmap in roadmaps:
            roadmap_id = roadmap.id
            roadmap_content = roadmap.content
            roadmap_title = roadmap.title
            
            task_result = await db.execute(select(RoadmapTask).where(RoadmapTask.roadmap_id == roadmap_id))
            tasks = task_result.scalars().all()
            
            has_completed = any(t.completed for t in tasks)
            if not has_completed:
                print(f"Reparsing roadmap: {roadmap_title}")
                for t in tasks:
                    await db.delete(t)
                await db.commit()
                
                await create_tasks_from_markdown(db, roadmap_id, roadmap_content)
            else:
                print(f"Skipping roadmap {roadmap_title} (has completed tasks)")

    await engine.dispose()

if __name__ == "__main__":
    asyncio.run(fix_roadmaps())
