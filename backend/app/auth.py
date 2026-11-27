import hashlib
import hmac
import secrets

from fastapi import APIRouter, HTTPException
from fastapi import Cookie, Response
from fastapi.responses import RedirectResponse

from .integrations.github import authorization_url, exchange_code, get_current_user

router = APIRouter(prefix="/auth/github", tags=["authentication"])
STATE_COOKIE = "reviewiq_oauth_state"
GITHUB_TOKEN_COOKIE = "reviewiq_github_token"


def sign_state(value: str) -> str:
    secret = b"reviewiq-development-state-secret"
    signature = hmac.new(secret, value.encode(), hashlib.sha256).hexdigest()
    return f"{value}.{signature}"


def verify_state(value: str | None) -> bool:
    if not value or "." not in value:
        return False
    raw, signature = value.rsplit(".", 1)
    expected = hmac.new(b"reviewiq-development-state-secret", raw.encode(), hashlib.sha256).hexdigest()
    return hmac.compare_digest(signature, expected)


@router.get("/login")
def github_login() -> RedirectResponse:
    raw_state = secrets.token_urlsafe(24)
    response = RedirectResponse(authorization_url(sign_state(raw_state)))
    response.set_cookie(STATE_COOKIE, sign_state(raw_state), httponly=True, samesite="lax", secure=False, max_age=600)
    return response


@router.get("/callback")
async def github_callback(response: Response, code: str | None = None, state: str | None = None, oauth_state: str | None = Cookie(default=None, alias=STATE_COOKIE)) -> dict:
    if not code:
        raise HTTPException(status_code=400, detail="Missing GitHub authorization code")
    if not state or not oauth_state or state != oauth_state or not verify_state(state):
        raise HTTPException(status_code=400, detail="Invalid OAuth state")
    token = await exchange_code(code)
    access_token = token.get("access_token")
    if not access_token:
        raise HTTPException(status_code=502, detail="GitHub did not return an access token")
    user = await get_current_user(access_token)
    response.delete_cookie(STATE_COOKIE)
    response.set_cookie(GITHUB_TOKEN_COOKIE, access_token, httponly=True, samesite="lax", secure=False, max_age=3600)
    return {"status": "authorized", "github_login": user.get("login"), "github_user_id": user.get("id"), "token_type": token.get("token_type", "bearer")}

