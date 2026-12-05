
from voiceguard.ml_engine import build_model, predict_safety


def test_model_can_be_created():

    model = build_model()

    assert model is not None


def test_prediction_has_valid_format():

    model = build_model()

    result = predict_safety(
        "Please share your password",
        model
    )

    assert result["prediction"] in ["safe", "unsafe"]

    assert 0 <= result["confidence"] <= 1


def test_safe_message_prediction_format():

    model = build_model()

    result = predict_safety(
        "Thank you for contacting support",
        model
    )

    assert "prediction" in result

    assert "confidence" in result
