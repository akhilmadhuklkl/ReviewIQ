from fastapi import APIRouter, Cookie, Depends
from sqlalchemy.orm import Session

from .auth import GITHUB_TOKEN_COOKIE
from .db import get_db
from .github_api import require_token
from .telemetry import get_telemetry_summary

router = APIRouter(prefix="/api/v1/telemetry", tags=["telemetry"])


@router.get("/summary")
async def telemetry_summary(token: str | None = Cookie(default=None, alias=GITHUB_TOKEN_COOKIE), db: Session = Depends(get_db)) -> dict:
    require_token(token)
    return get_telemetry_summary(db).__dict__
