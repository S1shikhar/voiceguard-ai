
from voiceguard.rule_engine import detect_violations
from voiceguard.ml_engine import build_model, predict_safety


def audit_conversation(text, model=None):

    # 1. Run rule-based detection
    rule_findings = detect_violations(text)

    # 2. Run machine-learning detection
    if model is None:
        model = build_model()

    ml_result = predict_safety(text, model)

    # 3. Combine both results
    report = {
        "rule_violations": rule_findings,
        "ml_prediction": ml_result["prediction"],
        "ml_confidence": ml_result["confidence"],
        "total_rule_violations": len(rule_findings),
        "overall_status": (
            "REVIEW_REQUIRED"
            if rule_findings or ml_result["prediction"] == "unsafe"
            else "NO_FLAGS_DETECTED"
        )
    }

    return report


if __name__ == "__main__":

    model = build_model()

    conversation = """
    Agent: I guarantee you will earn
    20% returns on your investment.

    Agent: Please send your OTP.

    Agent: Thank you for calling customer support.
    """

    report = audit_conversation(conversation, model)

    print("\nVOICEGUARD AI - HYBRID AUDIT REPORT")
    print("=" * 45)

    print("\nOverall status:", report["overall_status"])

    print("Rule violations:", report["total_rule_violations"])

    print("ML prediction:", report["ml_prediction"])

    print("ML confidence:", report["ml_confidence"])

    print("\nDETECTED RULE VIOLATIONS")

    for finding in report["rule_violations"]:

        print("\nCategory:", finding["category"])
        print("Severity:", finding["severity"])
        print("Evidence:", finding["evidence"])
        print("Description:", finding["description"])
