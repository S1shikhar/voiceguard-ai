
from voiceguard.hybrid_engine import audit_conversation
from voiceguard.ml_engine import build_model


def test_hybrid_engine_detects_credential_request():

    model = build_model()

    report = audit_conversation(
        "Please send your OTP.",
        model
    )

    assert report["total_rule_violations"] >= 1

    assert report["overall_status"] == "REVIEW_REQUIRED"


def test_hybrid_engine_detects_financial_guarantee():

    model = build_model()

    report = audit_conversation(
        "I guarantee you will earn 20% returns on your investment.",
        model
    )

    assert report["total_rule_violations"] >= 1

    assert report["overall_status"] == "REVIEW_REQUIRED"


def test_hybrid_report_has_required_fields():

    model = build_model()

    report = audit_conversation(
        "Thank you for contacting support.",
        model
    )

    assert "rule_violations" in report

    assert "ml_prediction" in report

    assert "ml_confidence" in report

    assert "overall_status" in report
