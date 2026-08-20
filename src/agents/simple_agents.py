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
# Detect agent intent. We are detecting which tool should handle which request
def detect_agent_intent(user_request: str) -> str:
    normalized_request = user_request.lower()

    if "quality" in normalized_request or "ml-ready" in normalized_request:
        return "data_quality"
    
    if "summary" in normalized_request or "processed" in normalized_request:
        return "pipeline_summary"
    
    if "rejected" in normalized_request:
        return "filter_rejected"
    
    if "pending" in normalized_request:
        return "filter_pending"
    
    if "settled" in normalized_request:
        return "filter_settled"
   
    if "claim id" in normalized_request or "claim_id" in normalized_request:
        return "claim_record_by_id"
    
    return "document_question"
