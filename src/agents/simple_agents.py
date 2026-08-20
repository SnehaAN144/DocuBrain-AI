import json 
from pathlib import Path
import re

from src.agents.document_tools import (
    ask_claim_documents,
    filter_claim_by_status,
    get_data_quality_status,
    summarize_pipeline_outputs,
    get_claim_record_by_id
)

from src.config.settings import AppSettings
# Extract claim id
def extract_claim_id(user_request: str) -> str | None:
    match = re.search(r"CLM\d+", user_request, re.IGNORECASE)
    return match.group(0).upper() if match else None
