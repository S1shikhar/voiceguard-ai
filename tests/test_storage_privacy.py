
import json
import sqlite3

import voiceguard.storage as storage


def test_database_stores_redacted_transcript_and_report(
    tmp_path,
    monkeypatch
):
    # Use a temporary database so your real audit history
    # is not changed by this test.
    test_database = tmp_path / "privacy_test.db"

    monkeypatch.setattr(
        storage,
        "DATABASE_PATH",
        test_database
    )

    storage.initialize_database()

    transcript = (
        "Customer email alex@example.com. OTP: 123456."
    )

    report = {
        "overall_status": "REVIEW_REQUIRED",
        "evidence": "Customer email alex@example.com"
    }

    saved = storage.save_audit(transcript, report)

    # Read the actual values stored in SQLite.
    with sqlite3.connect(test_database) as connection:

        row = connection.execute(
            """
            SELECT transcript, report_json
            FROM audit_logs
            WHERE id = ?
            """,
            (saved["audit_id"],)
        ).fetchone()

    stored_transcript = row[0]
    stored_report = json.loads(row[1])

    # Confirm sensitive information is absent.
    assert "alex@example.com" not in stored_transcript
    assert "123456" not in stored_transcript
    assert "alex@example.com" not in stored_report["evidence"]

    # Confirm redaction labels were stored.
    assert "[REDACTED_EMAIL]" in stored_transcript
    assert "[REDACTED]" in stored_transcript
