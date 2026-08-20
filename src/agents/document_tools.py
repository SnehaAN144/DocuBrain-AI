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

# Load claim dataset
def load_claim_dataset(settings: AppSettings) -> pd.DataFrame | None:
    dataset_path = settings.output_data_dir / "claim_dataset.csv"

    if not dataset_path.exists():
        return None
    
    return pd.read_csv(dataset_path)
# Summarize Pipeline Outputs
def summarize_pipeline_outputs(settings: AppSettings) -> dict:
    summary_path = settings.output_data_dir / "processing_summary.json"
    
    if not summary_path.exists():
        return{"error": "processing_summary.json was not found"}
    
    return load_json_file(summary_path)
# Get data quality report status
def get_data_quality_status(settings: AppSettings) -> dict:
    report_path = settings.output_data_dir / "data_quality_report.json"

    if not report_path.exists():
        return{"error": "data_quality_report.json was not found"}
    
    return load_json_file(report_path)
# Filter claim by status
def filter_claim_by_status(settings: AppSettings, status: str) -> list[dict]:
    dataframe = load_claim_dataset(settings=settings)

    if dataframe is None:
        return [{"error": "claim_dataset.csv was not found"}]
    
    filtered = dataframe[
        dataframe["claim_status"].astype(str).str.lower() == status.lower()
    ]

    return [
        normalize_claim_record(record)
        for record in filtered.to_dict(orient="records")
    ]
# Get Claim Fields
def get_claim_fields(settings: AppSettings, fields: list[str]) -> list[dict]:
    dataframe = load_claim_dataset(settings=settings)

    if dataframe is None:
        return[{"error": "claim_dataset.csv was not found"}]
    
    available_fields = set(dataframe.columns)
    selected_fields = [field for field in fields if field in available_fields]

    if not selected_fields:
        return [
            {
                "error": "No requested fields were found in claim_dataset.csv",
                "available_fields": list(dataframe.columns)
            }
        ]
    
    return [
        normalize_claim_record(record)
        for record in dataframe[selected_fields].to_dict(orient="records")
    ]

# Get Claim Record by Id
def get_claim_record_by_id(settings: AppSettings, claim_id: str) -> dict:
    dataframe = load_claim_dataset(settings=settings)
    if dataframe is None:
        return[{"error": "claim_dataset.csv was not found"}]
    
    filtered = dataframe[
        dataframe["claim_id"].str.lower() == claim_id.lower()
    ]

    if filtered.empty:
        return {"error": f"No claim record found for claim_id={claim_id}"}

    return normalize_claim_record(filtered.iloc[0].to_dict())

    # Get Claim Record by Patient
def get_claim_record_by_patient(settings: AppSettings, patient_name: str) -> list[dict]:
    dataframe = load_claim_dataset(settings=settings)
    if dataframe is None:
        return[{"error": "claim_dataset.csv was not found"}]
    
    filtered = dataframe[
            dataframe["patient_name"].str.contains(patient_name, case=False, na=False)
        ]
    if filtered.empty:
        return {"error": f"No claim record found for patient_name={patient_name}"}
    
    return [
        normalize_claim_record(record)
        for record in filtered.to_dict(orient="records")
    ]
