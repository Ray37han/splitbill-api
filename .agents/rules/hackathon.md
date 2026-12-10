# Competition Rules (Mission 01)

- Match problem statement API spec 100%: exact paths, JSON field names, validation rules, error formats, and HTTP status codes. Never rename fields or add wrapper keys.
- Always keep `GET /health` returning HTTP `200` (`{"status": "ok"}`).
- Run via `uvicorn app.main:app --host 0.0.0.0 --port $PORT`.
- Keep changes modular (`app/schemas.py`, `app/store.py`, `app/routers/`) to avoid merge conflicts.
- Never commit secrets or `.env` files.
- Run `pytest` before pushing to `main`.
