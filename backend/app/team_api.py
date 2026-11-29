from fastapi import APIRouter, Cookie, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from .auth import GITHUB_TOKEN_COOKIE
from .github_api import require_token
from .db import get_db
from .integrations.github import get_current_user
from .models import User
from .team_service import create_organization, list_user_organizations

router = APIRouter(prefix="/api/v1/teams", tags=["teams"])


class TeamCreateRequest(BaseModel):
    name: str = Field(min_length=2, max_length=255)


async def current_user(token: str | None, db: Session) -> User:
    github_user = await get_current_user(require_token(token))
    user = db.query(User).filter(User.github_user_id == str(github_user["id"])).first()
    if not user:
        user = User(github_user_id=str(github_user["id"]), login=github_user.get("login", "unknown"))
        db.add(user)
        db.commit()
        db.refresh(user)
    return user


@router.post("", status_code=201)
async def create_team(request: TeamCreateRequest, token: str | None = Cookie(default=None, alias=GITHUB_TOKEN_COOKIE), db: Session = Depends(get_db)) -> dict:
    user = await current_user(token, db)
    organization = create_organization(db, request.name, user)
    return {"id": organization.id, "name": organization.name, "role": "owner"}


@router.get("")
async def list_teams(token: str | None = Cookie(default=None, alias=GITHUB_TOKEN_COOKIE), db: Session = Depends(get_db)) -> dict:
    user = await current_user(token, db)
    return {"items": [{"id": item.id, "name": item.name} for item in list_user_organizations(db, user.id)]}
