import pandas as pd

REQUIRED_COLUMNS = {"customer_id", "name", "age", "city", "purchase_amount"}

def extract(path):
    """Read CSV input and validate the required schema."""
    df = pd.read_csv(path)
    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"Required columns are missing: {sorted(missing)}")
    return df
