
from fastapi.testclient import TestClient

from voiceguard.api import app


client = TestClient(app)


def test_health_endpoint():

    response = client.get("/health")

    assert response.status_code == 200


def test_audit_endpoint_accepts_transcript():

    response = client.post(
        "/audit",
        json={
            "transcript": (
                "Agent: Please send your OTP."
            )
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert "audit_id" in data
    assert "created_at" in data


def test_audit_history_endpoint():

    response = client.get("/audits")

    assert response.status_code == 200

    data = response.json()

    assert "audits" in data
    assert "total" in data

    assert isinstance(data["audits"], list)


def test_audit_rejects_missing_transcript():

    response = client.post(
        "/audit",
        json={}
    )

    assert response.status_code == 422
