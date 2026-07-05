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
        host="db.zvxbefqrvatdasvrpnhe.supabase.co",
        port=5432,
        user="zvxbefqrvatdasvrpnhe",
        password="aZxJGnuRPuXXvKFf",
        database="postgres",
        ssl="require"
    )

    result = await conn.fetchval("SELECT 1")
    print(result)

    await conn.close()

asyncio.run(main())