from fastapi import FastAPI
from .api import router

app = FastAPI(title="ReviewIQ API", version="0.1.0")
app.include_router(router)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "reviewiq-api"}


@app.get("/api/v1/status")
def status() -> dict[str, str]:
    return {"status": "ready", "phase": "project-setup"}

