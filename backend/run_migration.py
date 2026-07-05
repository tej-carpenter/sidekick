import asyncio
from sqlalchemy.ext.asyncio import create_async_engine
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
if DATABASE_URL and DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql+asyncpg://", 1)
elif DATABASE_URL and DATABASE_URL.startswith("postgresql://"):
    DATABASE_URL = DATABASE_URL.replace("postgresql://", "postgresql+asyncpg://", 1)

async def run_migration():
    engine = create_async_engine(DATABASE_URL, echo=True)
    
    with open("db_migration_fix.sql", "r") as f:
        sql = f.read()
        
    async with engine.begin() as conn:
        for statement in sql.split(';'):
            if statement.strip():
                # We need to execute text objects in SQLAlchemy 2.0
                from sqlalchemy import text
                await conn.execute(text(statement))
                
    print("Migration executed successfully!")

asyncio.run(run_migration())
