import re
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone


SECRET_PATTERNS = (
    re.compile(r"(?i)ghp_[A-Za-z0-9_\-]{20,}"),
    re.compile(r"(?i)AIza[A-Za-z0-9_\-]{20,}"),
    re.compile(r"(?i)(bearer\s+)[A-Za-z0-9._\-]+"),
    re.compile(r"(?i)(api[_-]?key\s*[:=]\s*)[^\s,;]+"),
)


@dataclass(frozen=True)
class SecretRotationRecord:
    secret_name: str
    rotated_at: datetime
    expires_at: datetime


@dataclass(frozen=True)
class RetentionPolicy:
    review_days: int = 30
    audit_days: int = 365


def redact_secrets(text: str) -> str:
    redacted = text
    for pattern in SECRET_PATTERNS:
        redacted = pattern.sub(lambda match: f"{match.group(1) if match.lastindex else ''}[REDACTED]", redacted)
    return redacted


def rotation_record(secret_name: str, *, now: datetime | None = None, lifetime_days: int = 90) -> SecretRotationRecord:
    rotated_at = now or datetime.now(timezone.utc)
    return SecretRotationRecord(secret_name, rotated_at, rotated_at + timedelta(days=lifetime_days))


def retention_expired(created_at: datetime, *, now: datetime | None = None, policy: RetentionPolicy = RetentionPolicy()) -> bool:
    current = now or datetime.now(timezone.utc)
    if created_at.tzinfo is None:
        created_at = created_at.replace(tzinfo=timezone.utc)
    return current >= created_at + timedelta(days=policy.review_days)


def export_review_data(review: dict) -> dict:
    return {key: value for key, value in review.items() if key not in {"access_token", "github_token", "secret", "api_key"}}


def delete_review_data(store: dict[str, dict], review_id: str) -> bool:
    return store.pop(review_id, None) is not None
