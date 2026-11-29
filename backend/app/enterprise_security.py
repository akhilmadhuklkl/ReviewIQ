from dataclasses import dataclass
from datetime import datetime, timezone
from enum import StrEnum
import hashlib
import json


class SSOProtocol(StrEnum):
    SAML = "saml"
    OIDC = "oidc"


@dataclass(frozen=True)
class SSOProviderConfig:
    organization_id: str
    protocol: SSOProtocol
    issuer: str
    client_id: str
    enabled: bool = True

    def validate(self) -> None:
        if not self.organization_id.strip() or not self.issuer.strip() or not self.client_id.strip():
            raise ValueError("organization_id, issuer, and client_id are required")


@dataclass(frozen=True)
class EnterpriseDataPolicy:
    retention_days: int = 30
    audit_retention_days: int = 365
    allow_export: bool = True
    allow_delete: bool = True

    def validate(self) -> None:
        if self.retention_days < 1 or self.audit_retention_days < self.retention_days:
            raise ValueError("retention periods are invalid")


@dataclass(frozen=True)
class AuditRecord:
    organization_id: str
    actor_id: str
    action: str
    target: str
    previous_hash: str
    record_hash: str
    created_at: datetime


def create_audit_record(organization_id: str, actor_id: str, action: str, target: str, previous_hash: str = "") -> AuditRecord:
    created_at = datetime.now(timezone.utc)
    payload = json.dumps([organization_id, actor_id, action, target, previous_hash, created_at.isoformat()], separators=(",", ":"))
    return AuditRecord(organization_id, actor_id, action, target, previous_hash, hashlib.sha256(payload.encode()).hexdigest(), created_at)


def verify_audit_chain(records: list[AuditRecord]) -> bool:
    return all(not index or record.previous_hash == records[index - 1].record_hash for index, record in enumerate(records))
