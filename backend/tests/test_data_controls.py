from datetime import datetime, timezone

from app.data_controls import RetentionPolicy, delete_review_data, export_review_data, redact_secrets, retention_expired, rotation_record


def test_redact_secrets_removes_provider_and_github_tokens() -> None:
    text = "ghp_abcdefghijklmnopqrstuvwxyz123456 API_KEY=super-secret-value Bearer abc.def"
    result = redact_secrets(text)
    assert "ghp_" not in result
    assert "super-secret-value" not in result
    assert "abc.def" not in result
    assert "[REDACTED]" in result


def test_rotation_and_retention_are_deterministic() -> None:
    now = datetime(2026, 1, 1, tzinfo=timezone.utc)
    record = rotation_record("github", now=now, lifetime_days=90)
    assert record.expires_at.day == 1
    assert retention_expired(now, now=datetime(2026, 2, 1, tzinfo=timezone.utc), policy=RetentionPolicy(review_days=30))


def test_export_excludes_secrets_and_delete_is_idempotent() -> None:
    store = {"r1": {"summary": "ok", "api_key": "secret"}}
    assert export_review_data(store["r1"]) == {"summary": "ok"}
    assert delete_review_data(store, "r1") is True
    assert delete_review_data(store, "r1") is False
