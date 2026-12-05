# VoiceGuard AI

**AI Voice Agent Safety & Invariant Verification Platform**

VoiceGuard AI is a prototype for auditing AI voice-agent conversation transcripts using a hybrid approach: deterministic rule-based detection and machine-learning text classification.

## Features

- Detects potential financial return guarantees.
- Flags requests for passwords, OTPs, and PINs.
- Detects high-pressure sales language.
- Combines rule-based and ML predictions.
- Displays evidence, severity, and audit results.
- Stores audit history with transcript-redaction safeguards.
- Provides a Streamlit dashboard and FastAPI backend.

> These are prototype categories, not official Yubi policy definitions. Human review is required for safety decisions.

## Technology Stack

- Python
- FastAPI and Uvicorn
- Streamlit
- Scikit-learn
- SQLite
- Pytest

## Project Setup

Python 3.11 or later is recommended.

Clone the repository:

```bash
git clone https://github.com/S1shikhar/voiceguard-ai.git
cd voiceguard-ai
```

Create and activate a virtual environment on Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

## Run the Application

**Terminal 1 — Start the API:**

```powershell
uvicorn voiceguard.api:app --host 127.0.0.1 --port 8001
```

API documentation: http://127.0.0.1:8001/docs

**Terminal 2 — Start the dashboard:**

```powershell
streamlit run dashboard/app.py
```

The dashboard will open in your browser.

## Run Tests

```powershell
python -m pytest -v
```

## Run the Load Test

Keep the API server running, then execute:

```powershell
python load_test.py
```

The load-test configuration and measured results are documented in `BENCHMARK.md` and `BENCHMARK_RESULTS.md`.

## Project Structure

```text
voiceguard-ai/
├── dashboard/
│   └── app.py
├── tests/
├── voiceguard/
│   ├── api.py
│   ├── hybrid_engine.py
│   ├── ml_engine.py
│   ├── privacy.py
│   ├── rule_engine.py
│   └── storage.py
├── BENCHMARK.md
├── BENCHMARK_RESULTS.md
├── SUBMISSION.md
├── benchmark.py
├── load_test.py
└── requirements.txt
```

## Performance Note

In one local test, the prototype processed 1,000 requests using 20 concurrent workers, with 100% successful responses and measured throughput of 78.71 requests per second.

These are local prototype measurements, not a guarantee of production capacity. Larger workloads, burst traffic, and production-like infrastructure require further testing.

## License and Usage

Developed as an individual engineering project for the Yubi Engineering Campus Challenge.