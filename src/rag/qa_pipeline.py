import json
from pathlib import Path
from  src.config.settings import AppSettings, validate_openai_settings
from src.rag.vector_store import search_vector_store

# Normalize a question before using it as cache key
def normalize_question(question: str) -> str:
    return " ".join(question.lower().strip().split())

# Return the JSON file path used for Cached RAG Answers
def get_rag_cache_path(output_dir: Path) -> Path:
    return output_dir / "rag_answers.json"

# Load previosly saved RAG answers as qa cache
def load_rag_cache(output_dir: Path) -> dict:
    cache_path = get_rag_cache_path(output_dir)

    if not cache_path.exists():
        return {}
    
    saved_responses = json.loads(cache_path.read_text(encoding="utf-8"))
    return {
        normalize_question(response["question"]): response 
        for response in saved_responses
    }
