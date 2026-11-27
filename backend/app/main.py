from fastapi import FastAPI
from .api import router
from .auth import router as auth_router

app = FastAPI(title="ReviewIQ API", version="0.1.0")
app.include_router(router)
app.include_router(auth_router)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "reviewiq-api"}


@app.get("/api/v1/status")
def status() -> dict[str, str]:
    return {"status": "ready", "phase": "project-setup"}

