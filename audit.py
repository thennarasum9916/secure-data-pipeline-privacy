import sqlite3
from datetime import datetime, timezone

def log_event(event_type, outcome, job_id="demo-job",
              error_category=None, database="secure_pipeline.db"):
    """Write operational metadata only; never log raw personal records or secrets."""
    with sqlite3.connect(database) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS audit_events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                job_id TEXT NOT NULL,
                event_type TEXT NOT NULL,
                outcome TEXT NOT NULL,
                error_category TEXT
            )
        """)
        conn.execute(
            """INSERT INTO audit_events
               (timestamp, job_id, event_type, outcome, error_category)
               VALUES (?, ?, ?, ?, ?)""",
            (datetime.now(timezone.utc).isoformat(), job_id,
             event_type, outcome, error_category)
        )
