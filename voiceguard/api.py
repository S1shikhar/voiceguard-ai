from voiceguard.storage import save_audit, get_recent_audits
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from voiceguard.hybrid_engine import audit_conversation
from voiceguard.ml_engine import build_model


# Create the FastAPI application
app = FastAPI(
    title="VoiceGuard AI",
    description="Hybrid AI Voice Agent Safety Auditing API",
    version="1.0.0"
)


# Train the demonstration model once when the API starts
model = build_model()


# Define the request format
class AuditRequest(BaseModel):

    transcript: str = Field(
        min_length=1,
        max_length=50000,
        description="Voice agent conversation transcript"
    )


# Health-check endpoint
@app.get("/health")
def health_check():

    return {
        "status": "running",
        "application": "VoiceGuard AI"
    }



@app.post("/audit")
def audit(request: AuditRequest):

    transcript = request.transcript.strip()

    if not transcript:
        raise HTTPException(
            status_code=400,
            detail="Transcript cannot be empty."
        )

    report = audit_conversation(
        transcript,
        model
    )

    # Save the audit in SQLite
    saved_record = save_audit(
        transcript,
        report
    )

    # Include the database ID in the response
    report["audit_id"] = saved_record["audit_id"]

    report["created_at"] = saved_record["created_at"]

    return report


# Retrieve recent audit records
@app.get("/audits")
def recent_audits(limit: int = 50):

    if limit < 1 or limit > 100:
        raise HTTPException(
            status_code=400,
            detail="Limit must be between 1 and 100."
        )

    return {
        "total": len(get_recent_audits(limit)),
        "audits": get_recent_audits(limit)
    }

