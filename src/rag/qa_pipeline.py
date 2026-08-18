import json
from pathlib import Path
from  src.config.settings import AppSettings, validate_openai_settings
from src.rag.vector_store import search_vector_store

# Normalize a question before using it as cache key
def normalize_question(question: str) -> str:
    return " ".join(question.lower().strip().split())


