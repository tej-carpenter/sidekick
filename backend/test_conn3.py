import asyncio
from sqlalchemy.ext.asyncio import async_engine_from_config
from sqlalchemy.pool import NullPool
import sqlalchemy
import os
from dotenv import load_dotenv
from uuid import uuid4

async def test():
    load_dotenv()
    db_url = os.environ.get('DATABASE_URL')
    
    config = {
        'sqlalchemy.url': db_url
    }
    
    engine = async_engine_from_config(
        config,
        prefix="sqlalchemy.",
        poolclass=NullPool,
        connect_args={'prepared_statement_name_func': lambda: f'__asyncpg_{uuid4()}__'}
    )
    
    async with engine.begin() as conn:
        await conn.execute(sqlalchemy.text('SELECT 1'))
    print('Success!')

if __name__ == "__main__":
    asyncio.run(test())
