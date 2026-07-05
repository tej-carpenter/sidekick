import asyncio
import os
from dotenv import load_dotenv
load_dotenv()
import asyncpg

async def main():
    dsn = os.getenv('DATABASE_URL').replace('postgresql+asyncpg://', 'postgresql://')
    conn = await asyncpg.connect(dsn)
    rows = await conn.fetch("SELECT table_name FROM information_schema.tables WHERE table_schema='public'")
    for r in rows:
        print(r['table_name'])
    await conn.close()

asyncio.run(main())
