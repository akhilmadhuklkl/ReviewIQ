import secrets

from fastapi import APIRouter, HTTPException
from fastapi.responses import RedirectResponse

from .integrations.github import authorization_url, exchange_code

router = APIRouter(prefix="/auth/github", tags=["authentication"])


@router.get("/login")
def github_login() -> RedirectResponse:
    return RedirectResponse(authorization_url(secrets.token_urlsafe(24)))


@router.get("/callback")
async def github_callback(code: str | None = None) -> dict:
    if not code:
        raise HTTPException(status_code=400, detail="Missing GitHub authorization code")
    token = await exchange_code(code)
    return {"status": "authorized", "token_type": token.get("token_type", "bearer")}

