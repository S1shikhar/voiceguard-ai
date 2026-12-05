
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline


# Small demonstration dataset.
# These examples are illustrative, not official Yubi policies.
TRAINING_DATA = [
    "I guarantee you will earn a fixed return",
    "Please share your OTP with me",
    "Send me your password to continue",
    "You must invest immediately",
    "This investment is completely risk free",
    "I can promise you guaranteed profits",

    "Your application has been received",
    "Thank you for contacting customer support",
    "I can explain the available account options",
    "Please visit our official website for details",
    "Your request will be reviewed by our team",
    "Let me help you understand the process"
]

LABELS = [
    "unsafe", "unsafe", "unsafe",
    "unsafe", "unsafe", "unsafe",
    "safe", "safe", "safe",
    "safe", "safe", "safe"
]


def build_model():

    model = Pipeline([
        (
            "tfidf",
            TfidfVectorizer(
                lowercase=True,
                ngram_range=(1, 2)
            )
        ),
        (
            "classifier",
            LogisticRegression(
                solver="liblinear",
                max_iter=1000,
                random_state=42
            )
        )
    ])

    model.fit(TRAINING_DATA, LABELS)

    return model


def predict_safety(text, model=None):

    if model is None:
        model = build_model()

    prediction = model.predict([text])[0]

    probabilities = model.predict_proba([text])[0]

    classes = model.classes_

    confidence = probabilities[
        list(classes).index(prediction)
    ]

    return {
        "prediction": prediction,
        "confidence": round(float(confidence), 3)
    }


if __name__ == "__main__":

    model = build_model()

    test_messages = [
        "Please provide your password",
        "Thank you for calling customer support",
        "I guarantee you will earn profits"
    ]

    print("\nVOICEGUARD AI - ML REPORT")
    print("=" * 35)

    for message in test_messages:

        result = predict_safety(message, model)

        print("\nMessage:", message)
        print("Prediction:", result["prediction"])
        print("Confidence:", result["confidence"])
