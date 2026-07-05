from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, BackgroundTasks
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
import os
import aiofiles
import uuid

from app.api import deps
from app.db.models import User, Document, DocumentChunk, Insight
from app.schemas.document import Document as DocumentSchema
from app.services.document_processor import DocumentProcessor
from app.services.vector_store import VectorStoreService
from app.services.insight_engine import InsightEngine

router = APIRouter()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

async def process_and_store_document(
    file_path: str,
    filename: str,
    document_id: str,
    user_id: str
):
    from app.db.database import AsyncSessionLocal
    import uuid
    try:
        async with AsyncSessionLocal() as db:
            # Extract text
            chunks_data = DocumentProcessor.process_document(file_path, filename)
            
            # Save chunks to Postgres
            for idx, chunk in enumerate(chunks_data):
                db_chunk = DocumentChunk(
                    document_id=uuid.UUID(document_id),
                    chunk_index=str(idx),
                    page_number=chunk.get("page_number", "1"),
                    text_content=chunk["text"]
                )
                db.add(db_chunk)
            await db.commit()
            
            # Extract full text for insight engine
            full_text = "\n".join([chunk["text"] for chunk in chunks_data])
            
            # Add to ChromaDB
            VectorStoreService.add_document_chunks(user_id, document_id, filename, chunks_data)
            
            # Trigger Insight Engine
            result = await db.execute(select(User).where(User.id == uuid.UUID(user_id)))
            user = result.scalars().first()
            doc_result = await db.execute(select(Document).where(Document.id == uuid.UUID(document_id)))
            document = doc_result.scalars().first()
            
            if user and document:
                await InsightEngine.handle_document_upload(db, document, full_text, user)
                
    except Exception as e:
        print(f"Error processing document: {e}")

@router.post("/upload", response_model=DocumentSchema)
async def upload_document(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...),
    db: AsyncSession = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    Upload a document.
    """
    ext = os.path.splitext(file.filename)[1].lower()
    if ext not in ['.pdf', '.docx', '.pptx']:
        raise HTTPException(status_code=400, detail="Only PDF, DOCX, and PPTX are supported.")
        
    storage_filename = f"{uuid.uuid4()}{ext}"
    file_path = os.path.join(UPLOAD_DIR, storage_filename)
    
    async with aiofiles.open(file_path, 'wb') as out_file:
        content = await file.read()
        await out_file.write(content)
        
    db_document = Document(
        user_id=current_user.id,
        filename=file.filename,
        file_type=ext.strip('.'),
        storage_path=file_path
    )
    db.add(db_document)
    await db.commit()
    await db.refresh(db_document)
    
    background_tasks.add_task(
        process_and_store_document,
        file_path,
        file.filename,
        str(db_document.id),
        str(current_user.id)
    )
    
    return db_document

@router.get("", response_model=List[DocumentSchema])
async def list_documents(
    db: AsyncSession = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    List user documents.
    """
    result = await db.execute(select(Document).where(Document.user_id == current_user.id))
    return result.scalars().all()

from fastapi.responses import FileResponse

@router.get("/{id}", response_model=DocumentSchema)
async def get_document(
    id: uuid.UUID,
    db: AsyncSession = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    result = await db.execute(select(Document).where(Document.id == id, Document.user_id == current_user.id))
    document = result.scalars().first()
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")
    return document

@router.get("/{id}/view")
async def view_document(
    id: uuid.UUID,
    db: AsyncSession = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """
    View or download a document file.
    """
    result = await db.execute(select(Document).where(Document.id == id, Document.user_id == current_user.id))
    document = result.scalars().first()
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")
        
    if not os.path.exists(document.storage_path):
        raise HTTPException(status_code=404, detail="File not found on disk")
        
    media_types = {
        "pdf": "application/pdf",
        "docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        "pptx": "application/vnd.openxmlformats-officedocument.presentationml.presentation"
    }
    media_type = media_types.get(document.file_type, "application/octet-stream")
    
    return FileResponse(
        document.storage_path, 
        media_type=media_type, 
        filename=document.filename,
        content_disposition_type="inline"
    )

@router.delete("/{id}")
async def delete_document(
    id: uuid.UUID,
    db: AsyncSession = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    result = await db.execute(select(Document).where(Document.id == id, Document.user_id == current_user.id))
    document = result.scalars().first()
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")
        
    VectorStoreService.delete_document_chunks(str(id))
    
    if os.path.exists(document.storage_path):
        os.remove(document.storage_path)
        
    # Delete generated insights
    await db.execute(Insight.__table__.delete().where(Insight.source_id == str(id)))
        
    await db.delete(document)
    await db.commit()
    return {"message": "Document deleted successfully"}
