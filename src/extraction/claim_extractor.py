import json
from pathlib import Path
import pandas as pd

from src.config.settings import AppSettings, validate_openai_settings
from src.validation.claim_schema import ClaimRecord

# Return the JSON path used to store extracted claim records.
def get_claim_records_path(output_dir: Path) -> Path:
    return output_dir / "claim_records.json"

# Load previosly extracted claim records from cache
def load_existing_claim_records(output_dir: Path) -> dict[str, ClaimRecord]:
    records_path = get_claim_records_path(output_dir)

    if not records_path.exists():
        return {}
    
    saved_records = json.loads(records_path.read_text(encoding="utf-8"))
    cache = {}

    for saved_record in saved_records:
        claim_record = ClaimRecord.model_validate(saved_record)

        if claim_record.claim_id:
            cache[claim_record.claim_id] = claim_record

    return cache