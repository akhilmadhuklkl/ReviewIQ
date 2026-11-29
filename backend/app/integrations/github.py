from urllib.parse import urlencode
import base64

import httpx

from ..config import settings

GITHUB_API = "https://api.github.com"


def authorization_url(state: str) -> str:
    params = {"client_id": settings.github_app_client_id or settings.github_client_id, "redirect_uri": f"{settings.api_base_url}/auth/github/callback", "scope": "read:user user:email", "state": state}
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


async def list_repositories(access_token: str, page: int = 1, per_page: int = 30) -> list[dict]:
    async with httpx.AsyncClient(timeout=30) as client:
        response = await client.get(f"{GITHUB_API}/user/repos", params={"page": page, "per_page": per_page, "sort": "updated"}, headers={"Accept": "application/vnd.github+json", "Authorization": f"Bearer {access_token}"})
        response.raise_for_status()
        return response.json()


async def list_pull_requests(access_token: str, owner: str, repo: str, page: int = 1, per_page: int = 30) -> list[dict]:
    async with httpx.AsyncClient(timeout=30) as client:
        response = await client.get(f"{GITHUB_API}/repos/{owner}/{repo}/pulls", params={"state": "open", "page": page, "per_page": per_page, "sort": "updated"}, headers={"Accept": "application/vnd.github+json", "Authorization": f"Bearer {access_token}"})
        response.raise_for_status()
        return response.json()


async def get_pull_request(access_token: str, owner: str, repo: str, number: int) -> dict:
    async with httpx.AsyncClient(timeout=30) as client:
        response = await client.get(f"{GITHUB_API}/repos/{owner}/{repo}/pulls/{number}", headers={"Accept": "application/vnd.github+json", "Authorization": f"Bearer {access_token}"})
        response.raise_for_status()
        return response.json()


async def get_pull_request_files(access_token: str, owner: str, repo: str, number: int, page: int = 1, per_page: int = 100) -> list[dict]:
    async with httpx.AsyncClient(timeout=60) as client:
        response = await client.get(f"{GITHUB_API}/repos/{owner}/{repo}/pulls/{number}/files", params={"page": page, "per_page": per_page}, headers={"Accept": "application/vnd.github+json", "Authorization": f"Bearer {access_token}"})
        response.raise_for_status()
        return response.json()


CONTEXT_PATHS = ("AGENTS.md", "CONTRIBUTING.md", ".github/copilot-instructions.md", ".github/review-guidelines.md", "README.md")


def decode_repository_file(item: dict, max_chars: int = 12000) -> tuple[str, str] | None:
    path = item.get("path")
    encoded = item.get("content")
    if not path or not encoded:
        return None
    try:
        content = base64.b64decode(encoded).decode("utf-8")
    except (ValueError, UnicodeDecodeError):
        return None
    return path, content[:max_chars]


async def get_repository_context_files(access_token: str, owner: str, repo: str, max_chars: int = 12000) -> dict[str, str]:
    context: dict[str, str] = {}
    async with httpx.AsyncClient(timeout=30) as client:
        for path in CONTEXT_PATHS:
            response = await client.get(f"{GITHUB_API}/repos/{owner}/{repo}/contents/{path}", headers={"Accept": "application/vnd.github+json", "Authorization": f"Bearer {access_token}"})
            if response.status_code == 404:
                continue
            response.raise_for_status()
            decoded = decode_repository_file(response.json(), max_chars)
            if decoded:
                context[decoded[0]] = decoded[1]
    return context

