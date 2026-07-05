import asyncio
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy import text
import os
from dotenv import load_dotenv

async def drop_all():
    load_dotenv()
    db_url = os.environ.get('DATABASE_URL')
    if '?' not in db_url:
        db_url += '?prepared_statement_cache_size=0'
    else:
        db_url += '&prepared_statement_cache_size=0'
    engine = create_async_engine(
        db_url,
        connect_args={
            "statement_cache_size": 0
        }
    )
    async with engine.begin() as conn:
        await conn.execute(text('DROP SCHEMA public CASCADE;'))
        await conn.execute(text('CREATE SCHEMA public;'))
        await conn.execute(text('GRANT ALL ON SCHEMA public TO postgres;'))
        await conn.execute(text('GRANT ALL ON SCHEMA public TO public;'))
    print('Dropped all tables in public schema.')

asyncio.run(drop_all())
