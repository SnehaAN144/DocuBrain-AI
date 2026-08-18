from pathlib import Path
from src.config.settings import AppSettings, validate_openai_settings
import chromadb

COLLECTION_NAME = "claim_document_chunks"

# Create embedding client
def create_embedding_client(settings: AppSettings):
    from langchain_openai import OpenAIEmbeddings

    return OpenAIEmbeddings(
        model=settings.embedding_model,
        api_key=settings.openai_api_key
    )

# Create or load a persistent chroma db collection
def create_chroma_collection(processed_dir: Path):
    vector_store_dir = processed_dir / "vector_store"
    vector_store_dir.mkdir(parents=True, exist_ok=True)
    
    client = chromadb.PersistentClient(path=str(vector_store_dir))
    return client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"}
    )
# Build chunk metadata
def build_chunk_metadata(chunk: dict) -> dict:
    return {
        "claim_id": chunk["claim_id"],
        "chunk_index": chunk["chunk_index"],
        "source_file": chunk["source_file"],
        "text_length": chunk.get("text_length", len(chunk["text"]))
    }

# Getting Existing Vector Ids
def get_existing_vector_ids(collection, chunk_ids: list[str]) -> list[str]:
    if not chunk_ids:
        return set()
    existing_items = collection.get(ids=chunk_ids, include=[])
    return set(existing_items.get("ids", []))

