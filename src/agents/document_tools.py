import json
from pathlib import Path
import pandas as pd

from src.config.settings import AppSettings
from src.rag.qa_pipeline import run_rag_question

MAX_QUERY_LIMIT = 20
DEFAULT_QUERY_LIMIT = 10

# Convert pandas missing values into JSON-friendly Python Values
def normalize_record_value(value):
    if pd.isna(value):
        return None
    return value
# Normalize one CSV claim record before returning it from an agent tool
def normalize_claim_record(record: dict) -> dict:
    return {
        column_name: normalize_record_value(value)
        for column_name, value in record.items()
    }
# Load JSON File
def load_json_file(file_path: Path) -> dict | list:
    return json.loads(file_path.read_text(encoding="utf-8"))