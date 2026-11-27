from urllib.parse import urlencode

import httpx

from ..config import settings


def authorization_url(state: str) -> str:
    params = {"client_id": settings.github_app_client_id or settings.github_client_id, "redirect_uri": "http://localhost:8000/auth/github/callback", "scope": "read:user user:email", "state": state}
    return "https://github.com/login/oauth/authorize?" + urlencode(params)


async def exchange_code(code: str) -> dict:
    async with httpx.AsyncClient(timeout=30) as client:
        response = await client.post("https://github.com/login/oauth/access_token", data={"client_id": settings.github_app_client_id or settings.github_client_id, "client_secret": settings.github_client_secret, "code": code}, headers={"Accept": "application/json"})
        response.raise_for_status()
        return response.json()


async def get_current_user(access_token: str) -> dict:
    async with httpx.AsyncClient(timeout=30) as client:
        response = await client.get("https://api.github.com/user", headers={"Accept": "application/vnd.github+json", "Authorization": f"Bearer {access_token}"})
        response.raise_for_status()
        return response.json()

