import asyncio
from app.db.database import AsyncSessionLocal
from app.db.models import Document, DocumentChunk
from sqlalchemy.future import select

async def run():
    async with AsyncSessionLocal() as session:
        # Get latest document
        result = await session.execute(select(Document).order_by(Document.created_at.desc()))
        docs = result.scalars().all()
        for doc in docs[:3]:
            print(f"Doc: {doc.filename}, Class: {doc.classification}")
            chunk_res = await session.execute(select(DocumentChunk).where(DocumentChunk.document_id == doc.id))
            chunks = chunk_res.scalars().all()
            print(f"  Chunks: {len(chunks)}")
            for c in chunks:
                print(f"    Chunk text len: {len(c.text_content)}")
                if len(c.text_content) < 100:
                    print(f"    Text: {c.text_content}")

if __name__ == "__main__":
    asyncio.run(run())
