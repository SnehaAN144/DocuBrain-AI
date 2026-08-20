import json
from pathlib import Path
import pandas as pd

from src.config.settings import AppSettings, validate_openai_settings
from src.validation.claim_schema import ClaimRecord

# Return the JSON path used to store extracted claim records.
def get_claim_records_path(output_dir: Path) -> Path:
    return output_dir / "claim_records.json"

