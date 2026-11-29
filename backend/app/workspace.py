from dataclasses import dataclass, replace
from datetime import datetime, timezone

from .teams import Membership, Permission, Role, require_permission


@dataclass(frozen=True)
class WorkspaceSettings:
    organization_id: str
    review_retention_days: int = 30
    require_comment_approval: bool = True
    default_review_role: Role = Role.REVIEWER


@dataclass(frozen=True)
class AuditEvent:
    organization_id: str
    actor_user_id: int
    action: str
    target: str
    created_at: datetime


def update_workspace_settings(actor: Membership, settings: WorkspaceSettings, **changes: object) -> WorkspaceSettings:
    require_permission(actor, Permission.MANAGE_SETTINGS)
    updated = replace(settings, **changes)
    if updated.review_retention_days < 1:
        raise ValueError("review_retention_days must be positive")
    return updated


def record_audit_event(actor: Membership, action: str, target: str) -> AuditEvent:
    return AuditEvent(actor.organization_id, actor.user_id, action, target, datetime.now(timezone.utc))
