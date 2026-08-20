import json
from datetime import UTC, datetime
from pathlib import Path
from uuid import uuid4

from langchain_openai import ChatOpenAI

from src.agents.document_tools import (
    ask_claim_documents,
    filter_claim_by_status,
    get_claim_fields,
    get_claim_record_by_id,
    get_claim_record_by_patient,
    get_data_quality_status,
    query_claim_dataset,
    summarize_pipeline_outputs,
)
from src.config.settings import AppSettings, validate_openai_settings
MAX_QUERY_LIMIT = 20
DEFAULT_QUERY_LIMIT = 10
UNSAFE_REQUEST_KEYWORDS = {
    "delete",
    "drop",
    "remove",
    "update",
    "insert",
    "overwrite",
    "truncate",
    "modify",
}

ALLOWED_TOOLS = {
    "summarize_pipeline_outputs",
    "get_data_quality_status",
    "filter_claim_by_status",
    "get_claim_fields",
    "get_claim_record_by_id",
    "get_claim_record_by_patient",
    "query_claim_dataset",
    "ask_claim_documents",
}
ALLOWED_CLAIM_STATUSES = {"Settled", "Rejected", "Pending"}
ALLOWED_CLAIM_FIELDS = {
    "claim_id",
    "policy_number",
    "patient_name",
    "hospital_name",
    "diagnosis",
    "admission_date",
    "discharge_date",
    "claim_type",
    "total_claim_amount",
    "approved_amount",
    "claim_status",
}
