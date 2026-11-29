import pytest

from app.teams import Membership, Role
from app.workspace import WorkspaceSettings, record_audit_event, update_workspace_settings


def test_workspace_admin_can_update_settings_and_audit_event_is_recorded() -> None:
    actor = Membership("org-1", 7, Role.ADMIN)
    settings = update_workspace_settings(actor, WorkspaceSettings("org-1"), review_retention_days=60)
    assert settings.review_retention_days == 60
    event = record_audit_event(actor, "settings.updated", "retention")
    assert event.actor_user_id == 7


def test_viewer_cannot_update_workspace_settings() -> None:
    with pytest.raises(PermissionError):
        update_workspace_settings(Membership("org-1", 7, Role.VIEWER), WorkspaceSettings("org-1"), review_retention_days=60)
