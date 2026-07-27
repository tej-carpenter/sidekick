# # test_db.py

# import asyncio
# import asyncpg

# async def main():
#     conn = await asyncpg.connect(
#         "postgresql+asyncpg://postgres.zvxbefqrvatdasvrpnhe:aZxJGnuRPuXXvKFf@db.zvxbefqrvatdasvrpnhe.supabase.co:5432/postgres"
#     )

#     row = await conn.fetchrow("SELECT 1")
#     print(row)

#     await conn.close()

# asyncio.run(main())
import asyncio
import asyncpg

async def main():
    conn = await asyncpg.connect(
        "postgresql://postgres.zvxbefqrvatdasvrpnhe:aZxJGnuRPuXXvKFf@aws-0-ap-southeast-1.pooler.supabase.com:5432/postgres"
    )

    result = await conn.fetchval("SELECT 1")
    print(f"Connection successful! Result: {result}")

    await conn.close()

asyncio.run(main())