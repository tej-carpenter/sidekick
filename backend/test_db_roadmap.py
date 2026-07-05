import asyncio
import os
import uuid
from dotenv import load_dotenv
load_dotenv()
from app.db.database import AsyncSessionLocal
from app.api.routes.roadmaps import create_tasks_from_markdown, recalculate_roadmap_progress
from app.db.models import Roadmap

markdown_content = """# Machine Learning Roadmap

## Phase 1

### Topic 1
* [ ] Task 1
* [ ] Task 2
"""

async def main():
    try:
        async with AsyncSessionLocal() as db:
            print("Creating dummy roadmap...")
            db_roadmap = Roadmap(
                user_id=uuid.UUID('4d8f051a-430a-4ca1-a903-5230db4683de'), # User ID created from previous test
                title="Test Roadmap",
                content=markdown_content
            )
            db.add(db_roadmap)
            await db.commit()
            await db.refresh(db_roadmap)
            print("Saved roadmap:", db_roadmap.id)
            
            print("Parsing tasks...")
            await create_tasks_from_markdown(db, db_roadmap.id, markdown_content)
            print("Tasks parsed successfully.")
            
            print("Recalculating progress...")
            await recalculate_roadmap_progress(db, db_roadmap.id)
            print("Progress recalculated successfully.")
    except Exception as e:
        print("EXCEPTION:", e)
        import traceback
        traceback.print_exc()

asyncio.run(main())
