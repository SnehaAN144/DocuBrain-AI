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