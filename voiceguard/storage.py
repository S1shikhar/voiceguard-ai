from voiceguard.privacy import (
    redact_sensitive_data,
    redact_sensitive_data_in_object
)
import json
import sqlite3

from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path


# Keep database inside the voiceguard folder
DATABASE_PATH = Path(__file__).resolve().parent / "audit.db"


@contextmanager
def get_connection():

    connection = sqlite3.connect(
        DATABASE_PATH,
        timeout=10
    )

    connection.row_factory = sqlite3.Row

    try:
        yield connection
        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def initialize_database():

    with get_connection() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS audit_logs (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                transcript TEXT NOT NULL,

                report_json TEXT NOT NULL,

                overall_status TEXT NOT NULL,

                created_at TEXT NOT NULL

            )
        """)


def save_audit(transcript, report):

    safe_transcript = redact_sensitive_data(transcript)
    safe_report = redact_sensitive_data_in_object(report)

    created_at = datetime.now(
        timezone.utc
    ).isoformat()

    with get_connection() as connection:

        cursor = connection.execute(
            """
            INSERT INTO audit_logs (
                transcript,
                report_json,
                overall_status,
                created_at
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                safe_transcript,
                json.dumps(safe_report),
                report["overall_status"],
                created_at
            )
        )

        audit_id = cursor.lastrowid

    return {
        "audit_id": audit_id,
        "created_at": created_at
    }


def get_recent_audits(limit=50):

    with get_connection() as connection:

        rows = connection.execute(
            """
            SELECT
                id,
                overall_status,
                created_at,
                report_json
            FROM audit_logs
            ORDER BY id DESC
            LIMIT ?
            """,
            (limit,)
        ).fetchall()

    results = []

    for row in rows:

        results.append({
            "audit_id": row["id"],
            "overall_status": row["overall_status"],
            "created_at": row["created_at"],
            "report": json.loads(row["report_json"])
        })

    return results


# Initialize database
initialize_database()
