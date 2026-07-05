import asyncio
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.pool import NullPool
from sqlalchemy import text
import os
from dotenv import load_dotenv
from uuid import uuid4

async def test():
    load_dotenv()
    db_url = os.environ.get('DATABASE_URL')
    
    engine = create_async_engine(
        db_url, 
        poolclass=NullPool, 
        connect_args={'prepared_statement_name_func': lambda: f'__asyncpg_{uuid4()}__'}
    )
    
    async with engine.begin() as conn:
        for i in range(5):
            await conn.execute(text('SELECT 1'))
    print('Success!')

asyncio.run(test())
