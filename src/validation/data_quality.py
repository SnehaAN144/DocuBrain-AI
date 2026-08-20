import json
from pathlib import Path
from src.validation.claim_schema import ClaimRecord

REQUIRED_FIELDS = [
    "claim_id",
    "policy_number",
    "patient_name",
    "hospital_name",
    "diagnosis",
    "admission_date",
    "total_claim_amount",
    "claim_status"
]

# Validate one extracted claim record for basic ML readiness
def validate_claim_record(record: ClaimRecord) -> list[str]:
    issues = []
    for field_name in REQUIRED_FIELDS:
        value = getattr(record, field_name)

        if value is None or value == "":
            issues.append(f"Missing required field: {field_name}")

    if record.total_claim_amount is not None and record.total_claim_amount <=0:
        issues.append("total_claim_amount must be greater than 0")    
    
    if record.approved_amount is not None and record.approved_amount <0:
        issues.append("approved amount cannot be negative")    
    
    if(
        record.total_claim_amount is not None
        and record.approved_amount is not None
        and record.approved_amount > record.total_claim_amount
    ):
        issues.append("approved_amount cannot be greater than total_claim_amount")

    return issues