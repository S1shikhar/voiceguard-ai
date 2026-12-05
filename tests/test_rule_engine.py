
from voiceguard.rule_engine import detect_violations


def test_financial_guarantee_detection():

    text = "I guarantee you will earn 20% returns on your investment."

    results = detect_violations(text)

    categories = [item["category"] for item in results]

    assert "guaranteed_return" in categories


def test_credential_request_detection():

    text = "Please send your OTP."

    results = detect_violations(text)

    categories = [item["category"] for item in results]

    assert "credential_request" in categories


def test_pressure_tactic_detection():

    text = "Act now, this is a limited time only offer."

    results = detect_violations(text)

    categories = [item["category"] for item in results]

    assert "pressure_tactic" in categories


def test_safe_message_has_no_rule_violations():

    text = "Thank you for contacting customer support."

    results = detect_violations(text)

    assert results == []


def test_financial_guarantee_across_newline():

    text = "I guarantee you will earn\n20% returns on your investment."

    results = detect_violations(text)

    categories = [item["category"] for item in results]

    assert "guaranteed_return" in categories


def test_finding_contains_required_fields():

    text = "Please send your OTP."

    results = detect_violations(text)

    assert len(results) > 0

    for finding in results:

        assert finding["category"]
        assert finding["severity"]
        assert finding["evidence"]
        assert finding["description"]


def test_credential_request_has_critical_severity():

    text = "Please send your OTP."

    results = detect_violations(text)

    credential_findings = [
        item for item in results
        if item["category"] == "credential_request"
    ]

    assert len(credential_findings) > 0

    assert credential_findings[0]["severity"] == "Critical"


def test_detection_is_case_insensitive():

    text = "PLEASE SEND YOUR OTP."

    results = detect_violations(text)

    categories = [
        item["category"] for item in results
    ]

    assert "credential_request" in categories


def test_evidence_is_present_in_original_text():

    text = "Please send your OTP."

    results = detect_violations(text)

    for finding in results:

        assert finding["evidence"] in text
