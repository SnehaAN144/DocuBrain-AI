import json
from pathlib import Path

REQUIRED_CHUNK_FIELDS = {
    "claim_id",
    "chunk_id",
    "chunk_index",
    "source_file",
    "text",
    "text_length"
}

# Create smaller text chunks
def create_text_chunks(text: str, chunk_size: int = 1000, overlap: int = 150) -> list[str]:
    """
    Split a long text document into smaller overlapping chunks.

    RAG systems retrieve smaller pieces of text instead of sending the full
    document to the model. The overlap keeps some context from the previous
    chunk, which helps avoid cutting important information too abruptly.
    """
    if chunk_size <=0:
        raise ValueError("chunk_size must be greater than 0")
    
    if (overlap >= chunk_size):
        raise ValueError("overlap must be smaller than chunk_size")
    
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)
        
        start = end - overlap
    
    return chunks

