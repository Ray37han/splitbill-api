from fastapi import FastAPI

app = FastAPI(title="SplitBill API", version="0.1.0")


@app.get("/")
def root() -> dict[str, str]:
    """Return API status."""
    return {"message": "SplitBill API"}


@app.get("/health")
def health() -> dict[str, str]:
    """Health check endpoint."""
    return {"status": "ok"}
