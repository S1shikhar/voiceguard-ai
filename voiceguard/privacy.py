
import re


def redact_sensitive_data(text):
    """
    Redact common sensitive information before storage.
    This is a prototype, not a complete PII detector.
    """

    # Email addresses
    text = re.sub(
        r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
        "[REDACTED_EMAIL]",
        text
    )

    # Phone-like numbers (10-15 digits, allowing separators)
    text = re.sub(
        r"(?<!\w)(?:\+?\d[\d\s().-]{8,}\d)(?!\w)",
        "[REDACTED_PHONE]",
        text
    )

    # Explicit OTP or PIN values
    text = re.sub(
        r"\b(otp|pin)\s*[:=-]?\s*\d{4,8}\b",
        r"\1 [REDACTED]",
        text,
        flags=re.IGNORECASE
    )

    return text


if __name__ == "__main__":

    sample = (
        "Customer email: alex@example.com. "
        "Phone: +91 9876543210. "
        "OTP: 123456."
    )

    print("Original:", sample)
    print("Redacted:", redact_sensitive_data(sample))



def redact_sensitive_data_in_object(value):
    """
    Recursively redact sensitive information in report data.
    Preserves dictionaries, lists, numbers and other data types.
    """

    if isinstance(value, str):
        return redact_sensitive_data(value)

    if isinstance(value, dict):
        return {
            key: redact_sensitive_data_in_object(item)
            for key, item in value.items()
        }

    if isinstance(value, list):
        return [
            redact_sensitive_data_in_object(item)
            for item in value
        ]

    return value
