import asyncio
from sqlalchemy import update
from app.db.database import AsyncSessionLocal
from app.db.models import Event

async def run():
    async with AsyncSessionLocal() as session:
        await session.execute(update(Event).where(Event.is_synced == None).values(is_synced=False))
        await session.commit()
        print('Fixed is_synced nulls')

if __name__ == "__main__":
    asyncio.run(run())
