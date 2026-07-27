import chromadb
from chromadb.config import Settings
import uuid
import google.generativeai as genai
from app.core.config import settings
import logging

logger = logging.getLogger(__name__)
# Initialize ChromaDB client
chroma_client = chromadb.PersistentClient(path=settings.CHROMA_PERSIST_DIRECTORY)

# Note: We can use a Gemini embedding model or sentence-transformers. 
# ChromaDB has a default embedding function, but let's use the default for simplicity or Gemini if needed.
# Using Chroma's default `all-MiniLM-L6-v2` via chromadb.utils.embedding_functions is straightforward.
from chromadb.utils import embedding_functions

# To keep it lightweight and not require PyTorch locally, we will use the default sentence transformer
# built into Chroma, or we can use Gemini. Let's use Gemini since we have the API key.
class GeminiEmbeddingFunction(embedding_functions.EmbeddingFunction):
    def __init__(self, api_key: str):
        genai.configure(api_key=api_key)
        
    def __call__(self, input: list[str]) -> list[list[float]]:
        embeddings = []
        for text in input:
            result = genai.embed_content(
                model="models/gemini-embedding-001",
                content=text,
                task_type="retrieval_document"
            )
            embeddings.append(result['embedding'])
        return embeddings

gemini_ef = GeminiEmbeddingFunction(api_key=settings.GEMINI_API_KEY)

# Get or create a collection for document chunks
collection = chroma_client.get_or_create_collection(
    name="academic_documents",
    embedding_function=gemini_ef
)

class VectorStoreService:
    @staticmethod
    def add_document_chunks(user_id: str, document_id: str, filename: str, chunks_data: list[dict]):
        """Add chunks to ChromaDB."""
        ids = []
        documents = []
        metadatas = []
        
        for idx, chunk in enumerate(chunks_data):
            chunk_id = f"{document_id}_{idx}"
            ids.append(chunk_id)
            documents.append(chunk["text"])
            metadatas.append({
                "user_id": str(user_id),
                "document_id": str(document_id),
                "filename": filename,
                "page_number": chunk.get("page_number", "1")
            })
            
        if ids:
            collection.add(
                ids=ids,
                documents=documents,
                metadatas=metadatas
            )
            
    @staticmethod
    def search_context(user_id: str, query: str, n_results: int = 5) -> list[dict]:
        """Search for relevant chunks for a specific user."""
        try:
            results = collection.query(
                query_texts=[query],
                n_results=n_results,
                where={"user_id": str(user_id)}
            )
            
            contexts = []
            if results["documents"] and len(results["documents"]) > 0:
                docs = results["documents"][0]
                metas = results["metadatas"][0]
                
                for doc, meta in zip(docs, metas):
                    contexts.append({
                        "text": doc,
                        "source": meta.get("filename", "Unknown"),
                        "page": meta.get("page_number", "1")
                    })
            return contexts
        except Exception as e:
            logger.exception(f"Error querying ChromaDB: {e}")
            return []

    @staticmethod
    def delete_document_chunks(document_id: str):
        try:
            collection.delete(
                where={"document_id": str(document_id)}
            )
        except Exception as e:
            logger.exception(f"Error deleting from ChromaDB: {e}")
