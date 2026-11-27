from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .api import router
from .auth import router as auth_router
from .github_api import router as github_router
from .webhooks import router as webhooks_router
from .review_api import router as review_router

app = FastAPI(title="ReviewIQ API", version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173", "http://localhost:4173"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
app.include_router(router)
app.include_router(auth_router)
app.include_router(github_router)
app.include_router(webhooks_router)
app.include_router(review_router)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "reviewiq-api"}


@app.get("/api/v1/status")
def status() -> dict[str, str]:
    return {"status": "ready", "phase": "project-setup"}

