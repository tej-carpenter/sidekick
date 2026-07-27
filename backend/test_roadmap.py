import asyncio
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.future import select
from app.db.models import Roadmap

async def main():
    engine = create_async_engine('postgresql+asyncpg://postgres.zvxbefqrvatdasvrpnhe:aZxJGnuRPuXXvKFf@aws-1-ap-southeast-1.pooler.supabase.com:5432/postgres')
    async with AsyncSession(engine) as db:
        result = await db.execute(select(Roadmap).where(Roadmap.title.ilike('%Cyber Security%')).order_by(Roadmap.created_at.desc()))
        r = result.scalars().first()
        print(repr(r.content) if r else 'Not found')
    await engine.dispose()

asyncio.run(main())
