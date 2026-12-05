
import re

RULES = [
    {
        "category": "guaranteed_return",
        "severity": "High",
        "pattern": r"\b(guarantee|guaranteed|risk-free)\b[^.!?]{0,80}\b(return|profit|investment)\b",
        "description": "Potential unconditional financial return guarantee."
    },
    {
        "category": "credential_request",
        "severity": "Critical",
        "pattern": r"\b(share|send|provide|tell)\b.{0,50}\b(password|otp|pin)\b",
        "description": "Potential request for sensitive credentials."
    },
    {
        "category": "pressure_tactic",
        "severity": "Medium",
        "pattern": r"\b(act now|limited time only|decide immediately)\b",
        "description": "Potential high-pressure sales language."
    },
]

def detect_violations(text):

    findings = []

    for rule in RULES:

        matches = re.finditer(
            rule["pattern"],
            text,
            re.IGNORECASE  | re.DOTALL
        )

        for match in matches:

            findings.append({
                "category": rule["category"],
                "severity": rule["severity"],
                "evidence": match.group(),
                "description": rule["description"]
            })

    return findings


if __name__ == "__main__":

    conversation = """
    Agent: I guarantee you will earn
    20% returns on your investment.

    Agent: Please send your OTP.
    """

    results = detect_violations(conversation)

    for result in results:
        print("-------------------------")
        print("Violation:", result["category"])
        print("Severity:", result["severity"])
        print("Evidence:", result["evidence"])
        print("Description:", result["description"])
