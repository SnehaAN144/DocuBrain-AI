from pathlib import Path
from pydantic import BaseModel, Field
import json

class ClaimRecord(BaseModel):
    claim_id: str | None = Field(default=None, description="Unique claim number")
    policy_number: str | None = Field(default=None, description="Insurance policy ID")
    patient_name: str | None = Field(default=None, description="Name of the patient")
    hospital_name: str | None = Field(default=None, description="Hospital name")
    diagnosis: str | None = Field(default=None, description="Primary diagnosis")
    admission_date: str | None = Field(default=None, description="Date of admission")
    discharge_date: str | None = Field(default=None, description="Date of discharge")
    claim_type: str | None = Field(default=None, description="Cashless or reimbursement")
    total_claim_amount: float | None = Field(
        default=None,
        description="Total amount claimed or billed",
    )
    approved_amount: float | None = Field(
        default=None,
        description="Approved or payable claim amount when available",
    )
    claim_status: str | None = Field(
        default=None,
        description="Claim status such as approved, rejected, or pending",
    )
