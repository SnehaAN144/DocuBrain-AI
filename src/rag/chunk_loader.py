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