import sqlite3

def load_protected(df, database="secure_pipeline.db"):
    """Store protected records in a SQLite table."""
    with sqlite3.connect(database) as conn:
        df.to_sql("protected_customers", conn, if_exists="replace", index=False)
