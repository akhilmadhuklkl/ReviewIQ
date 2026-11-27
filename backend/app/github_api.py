from fastapi import APIRouter, Cookie, HTTPException, Query

from .auth import GITHUB_TOKEN_COOKIE
from .integrations.github import list_pull_requests, list_repositories

router = APIRouter(prefix="/api/v1/github", tags=["github"])


def require_token(token: str | None) -> str:
    if not token:
        raise HTTPException(status_code=401, detail="GitHub authentication required")
    return token


@router.get("/repositories")
async def repositories(page: int = Query(1, ge=1), per_page: int = Query(30, ge=1, le=100), token: str | None = Cookie(default=None, alias=GITHUB_TOKEN_COOKIE)) -> dict:
    items = await list_repositories(require_token(token), page, per_page)
    return {"items": [{"id": item["id"], "full_name": item["full_name"], "private": item["private"], "default_branch": item.get("default_branch")} for item in items]}


@router.get("/repositories/{owner}/{repo}/pull-requests")
async def pull_requests(owner: str, repo: str, page: int = Query(1, ge=1), per_page: int = Query(30, ge=1, le=100), token: str | None = Cookie(default=None, alias=GITHUB_TOKEN_COOKIE)) -> dict:
    items = await list_pull_requests(require_token(token), owner, repo, page, per_page)
    return {"items": [{"number": item["number"], "title": item["title"], "state": item["state"], "html_url": item["html_url"], "head_sha": item["head"]["sha"]} for item in items]}

