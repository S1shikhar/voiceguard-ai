
from voiceguard.privacy import (
    redact_sensitive_data,
    redact_sensitive_data_in_object
)


def test_email_is_redacted():
    result = redact_sensitive_data(
        "Contact alex@example.com"
    )
    assert "alex@example.com" not in result
    assert "[REDACTED_EMAIL]" in result


def test_otp_is_redacted():
    result = redact_sensitive_data(
        "Customer OTP: 123456"
    )
    assert "123456" not in result


def test_nested_report_is_redacted():
    report = {
        "status": "REVIEW_REQUIRED",
        "findings": [
            {"evidence": "Customer email alex@example.com"}
        ]
    }

    safe_report = redact_sensitive_data_in_object(report)
    evidence = safe_report["findings"][0]["evidence"]

    assert "alex@example.com" not in evidence
    assert safe_report["status"] == "REVIEW_REQUIRED"
