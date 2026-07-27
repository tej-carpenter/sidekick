import asyncio
from sqlalchemy.future import select
from app.db.database import AsyncSessionLocal
from app.db.models import Document, Event

async def run():
    async with AsyncSessionLocal() as session:
        docs = (await session.execute(select(Document))).scalars().all()
        print('--- DOCS ---')
        for d in docs:
            print(f"{d.filename} - {d.classification}")
        
        evs = (await session.execute(select(Event))).scalars().all()
        print('--- EVENTS ---')
        for e in evs:
            print(f"{e.title} - {e.event_date} - {getattr(e, 'status', 'No Status')}")

if __name__ == "__main__":
    asyncio.run(run())
