import asyncio
import os
from sqlalchemy.future import select
from app.db.database import AsyncSessionLocal
from app.db.models import Document
from app.api.routes.documents import process_and_store_document

async def repair_all_documents():
    print("Starting document repair process...")
    async with AsyncSessionLocal() as db:
        result = await db.execute(select(Document))
        documents = result.scalars().all()
        
        for doc in documents:
            print(f"Reprocessing document: {doc.filename}")
            try:
                # We re-run the exact same background task that failed earlier!
                await process_and_store_document(
                    file_path=doc.storage_path,
                    filename=doc.filename,
                    document_id=str(doc.id),
                    user_id=str(doc.user_id)
                )
                print(f"Successfully processed {doc.filename}")
            except Exception as e:
                print(f"Failed to process {doc.filename}: {e}")

if __name__ == "__main__":
    asyncio.run(repair_all_documents())
