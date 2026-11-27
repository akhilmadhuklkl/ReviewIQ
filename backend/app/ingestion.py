import hashlib
import hmac
import json

from .config import settings


def verify_signature(body: bytes, signature: str | None) -> bool:
    if not settings.github_webhook_secret or not signature or not signature.startswith("sha256="):
        return False
    expected = hmac.new(settings.github_webhook_secret.encode(), body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(signature.removeprefix("sha256="), expected)


def parse_pull_request_event(body: bytes) -> dict:
    payload = json.loads(body)
    repository = payload.get("repository") or {}
    pull_request = payload.get("pull_request") or {}
    return {
        "delivery_id": payload.get("installation", {}).get("id") or payload.get("sender", {}).get("id"),
        "action": payload.get("action"),
        "repository_id": repository.get("id"),
        "repository_full_name": repository.get("full_name"),
        "pull_request_number": pull_request.get("number") or payload.get("number"),
        "pull_request_title": pull_request.get("title"),
        "head_sha": (pull_request.get("head") or {}).get("sha"),
    }

