# VoiceGuard AI

**AI Voice Agent Safety and Invariant Verification Platform**

VoiceGuard AI is a prototype that audits AI voice-agent conversation transcripts using a hybrid rule-based and machine-learning approach.

## Features

- Rule-based detection of potential safety violations.
- Machine-learning text classification.
- Hybrid safety assessment.
- Severity levels and evidence for detected violations.
- Streamlit dashboard.
- FastAPI backend.
- Audit history with transcript-redaction safeguards.
- Automated tests and performance benchmarks.

## Technology Stack

- Python
- FastAPI
- Streamlit
- Scikit-learn
- SQLite
- Pytest

## Setup

Clone the repository:

```bash
git clone https://github.com/S1shikhar/voiceguard-ai.git
cd voiceguard-ai
```

Create and activate a virtual environment:

**Windows PowerShell**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run the Application

Start the API:

```bash
uvicorn voiceguard.api:app --reload --port 8001
```

In another terminal, activate the virtual environment and start the dashboard:

```bash
streamlit run dashboard/app.py
```

## Run Tests

```bash
python -m pytest -v
```

## Performance Testing

Run the API load test while the API server is running:

```bash
python load_test.py
```

See `BENCHMARK_RESULTS.md` for measured local results.

## Limitations

This is an engineering prototype, not a production safety certification system. Its ML confidence is not calibrated, and human review is required for safety decisions. The benchmark results do not establish production capacity.

## Project Submission

See [SUBMISSION.md](SUBMISSION.md) for the problem definition, architecture, invariants, benchmarks, trade-offs, and AI assistance audit log.