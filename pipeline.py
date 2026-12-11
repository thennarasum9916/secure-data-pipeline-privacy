import os
from pathlib import Path
from extract import extract
from transform import clean_records
from anonymize import pseudonymize_and_generalize
from load import load_protected
from audit import log_event

ROOT = Path(__file__).resolve().parents[1]

def run_pipeline(csv_path=None, database=None):
    csv_path = csv_path or ROOT / "dataset" / "customers.csv"
    database = database or ROOT / "secure_pipeline.db"
    secret = os.environ.get("PSEUDONYM_SECRET")
    if not secret:
        raise RuntimeError(
            "Set PSEUDONYM_SECRET in your environment before running the pipeline."
        )

    raw = extract(csv_path)
    log_event("dataset_extracted", "success", database=str(database))
    cleaned = clean_records(raw)
    log_event("data_validated", "success", database=str(database))
    protected = pseudonymize_and_generalize(cleaned, secret)
    log_event("pii_transformation", "success", database=str(database))
    load_protected(protected, database=str(database))
    log_event("protected_data_loaded", "success", database=str(database))
    return {"input_count": len(raw), "protected_count": len(protected)}

if __name__ == "__main__":
    print(run_pipeline())
