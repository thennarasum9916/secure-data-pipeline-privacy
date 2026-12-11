import pandas as pd

def clean_records(df):
    """Remove duplicates, coerce numeric fields, and validate basic ranges."""
    cleaned = df.drop_duplicates().copy()
    cleaned["age"] = pd.to_numeric(cleaned["age"], errors="coerce")
    cleaned["purchase_amount"] = pd.to_numeric(
        cleaned["purchase_amount"], errors="coerce"
    )
    cleaned = cleaned.dropna(subset=["age", "purchase_amount"])
    cleaned = cleaned[
        cleaned["age"].between(0, 120)
        & cleaned["purchase_amount"].between(0, 1_000_000)
    ].copy()
    return cleaned
