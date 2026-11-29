from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from redis import Redis
from sqlalchemy import text
from .api import router
from .auth import router as auth_router
from .github_api import router as github_router
from .webhooks import router as webhooks_router
from .review_api import router as review_router
from .team_api import router as team_router
from .telemetry_api import router as telemetry_router
from .demo_api import router as demo_router
from .config import settings
from .db import engine

app = FastAPI(
    title="ReviewIQ API",
    version="0.1.0",
    description="AI-powered pull-request review and risk intelligence API. GitHub-backed routes use the HttpOnly authentication cookie.",
    contact={"name": "ReviewIQ engineering"},
    license_info={"name": "Private project"},
    openapi_tags=[
        {"name": "reviews", "description": "Queue reviews and retrieve task status."},
        {"name": "github", "description": "Read authorized repositories, pull requests, and diffs."},
        {"name": "teams", "description": "Create and list organizations."},
        {"name": "telemetry", "description": "Review usage and cost summaries."},
    ],
)
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173", "http://localhost:5174", "http://localhost:4173"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
app.include_router(router)
app.include_router(auth_router)
app.include_router(github_router)
app.include_router(webhooks_router)
app.include_router(review_router)
app.include_router(team_router)
app.include_router(telemetry_router)
app.include_router(demo_router)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "reviewiq-api"}


@app.get("/api/v1/status")
def status() -> dict[str, str]:
    return {"status": "ready", "phase": "project-setup"}


@app.get("/ready")
def readiness() -> dict[str, object]:
    checks: dict[str, str] = {}
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        checks["database"] = "ok"
    except Exception:
        checks["database"] = "unavailable"
    try:
        Redis.from_url(settings.redis_url, socket_connect_timeout=1).ping()
        checks["redis"] = "ok"
    except Exception:
        checks["redis"] = "unavailable"
    ready = all(value == "ok" for value in checks.values())
    return {"status": "ready" if ready else "degraded", "checks": checks}

