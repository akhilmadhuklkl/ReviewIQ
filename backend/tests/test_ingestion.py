import hashlib
import hmac
import json

from app.config import settings
from app.ingestion import verify_signature


def test_webhook_signature(monkeypatch) -> None:
    body = b'{"action":"opened"}'
    secret = "test-secret"
    expected = "sha256=" + hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    monkeypatch.setattr(settings, "github_webhook_secret", secret)
    assert verify_signature(body, expected)
    assert not verify_signature(body, expected + "x")
    assert json.loads(body)["action"] == "opened"

