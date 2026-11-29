from dataclasses import dataclass
from enum import StrEnum


class Role(StrEnum):
    OWNER = "owner"
    ADMIN = "admin"
    REVIEWER = "reviewer"
    VIEWER = "viewer"


class Permission(StrEnum):
    MANAGE_TEAM = "manage_team"
    MANAGE_SETTINGS = "manage_settings"
    RUN_REVIEW = "run_review"
    PUBLISH_COMMENT = "publish_comment"
    VIEW_REVIEW = "view_review"


ROLE_PERMISSIONS: dict[Role, frozenset[Permission]] = {
    Role.OWNER: frozenset(Permission),
    Role.ADMIN: frozenset({Permission.MANAGE_TEAM, Permission.MANAGE_SETTINGS, Permission.RUN_REVIEW, Permission.PUBLISH_COMMENT, Permission.VIEW_REVIEW}),
    Role.REVIEWER: frozenset({Permission.RUN_REVIEW, Permission.PUBLISH_COMMENT, Permission.VIEW_REVIEW}),
    Role.VIEWER: frozenset({Permission.VIEW_REVIEW}),
}


@dataclass(frozen=True)
class Organization:
    id: str
    name: str


@dataclass(frozen=True)
class Membership:
    organization_id: str
    user_id: int
    role: Role


def has_permission(membership: Membership, permission: Permission) -> bool:
    return permission in ROLE_PERMISSIONS[membership.role]


def require_permission(membership: Membership, permission: Permission) -> None:
    if not has_permission(membership, permission):
        raise PermissionError(f"Role '{membership.role.value}' cannot perform '{permission.value}'.")
