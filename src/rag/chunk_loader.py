import json
from pathlib import Path

REQUIRED_RAG_FIELDS = {
    "claim_id",
    "chunk_id",
    "chunk_index",
    "source_file",
    "text",
}
# Loading the chunk file
def load_chunk_file(chunk_file: Path) -> list[dict]:
    return json.loads(chunk_file.read_text(encoding="utf-8"))

# Validating whether chunk is fine or not
def validate_rag_chunk(chunk_record: dict) -> bool:
    has_required_fields = REQUIRED_RAG_FIELDS.issubset(chunk_record)
    has_text = bool(chunk_record.get("text", "").strip())
    return has_required_fields and has_text