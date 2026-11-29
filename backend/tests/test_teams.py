import pytest

from app.teams import Membership, Permission, Role, has_permission, require_permission


def test_reviewer_can_run_and_publish_reviews() -> None:
    membership = Membership("org-1", 7, Role.REVIEWER)
    assert has_permission(membership, Permission.RUN_REVIEW)
    assert has_permission(membership, Permission.PUBLISH_COMMENT)
    assert not has_permission(membership, Permission.MANAGE_TEAM)


def test_viewer_can_only_view() -> None:
    membership = Membership("org-1", 7, Role.VIEWER)
    assert has_permission(membership, Permission.VIEW_REVIEW)
    with pytest.raises(PermissionError):
        require_permission(membership, Permission.RUN_REVIEW)


def test_owner_has_all_permissions() -> None:
    membership = Membership("org-1", 7, Role.OWNER)
    for permission in Permission:
        require_permission(membership, permission)
