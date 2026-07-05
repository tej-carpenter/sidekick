import asyncio
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.pool import NullPool
import sqlalchemy
import os
from dotenv import load_dotenv

async def test():
    load_dotenv()
    db_url = os.environ.get('DATABASE_URL')
    
    # Just testing create_engine with prepared_statement_cache_size=0
    engine = create_async_engine(
        db_url, 
        poolclass=NullPool,
        # prepared_statement_cache_size=0  # Wait, I'll pass this as kwarg to see if it errors
        connect_args={'prepared_statement_name_func': lambda: 'test'}
    )
    
    async with engine.begin() as conn:
        await conn.execute(sqlalchemy.text('SELECT 1'))
    print('Success!')

if __name__ == "__main__":
    asyncio.run(test())
