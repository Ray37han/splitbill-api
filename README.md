# SplitBill API

FastAPI service for Mission 01: Online Preliminary Round.

## Tech Stack
- Python 3.12+
- FastAPI + Uvicorn
- Pydantic v2
- Pytest + HTTPX

## Setup & Run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}
```

## Tests

```bash
pytest
```

## AI Tools Used
- Antigravity (code scaffolding, testing, GitHub setup)
