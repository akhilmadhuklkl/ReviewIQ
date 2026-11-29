from app.models import Membership, Organization, User


def test_team_models_define_persistence_contract() -> None:
    assert Organization.__tablename__ == "organizations"
    assert Membership.__tablename__ == "memberships"
    assert {"name", "created_by_user_id"} <= set(Organization.__table__.columns.keys())
    assert {"organization_id", "user_id", "role"} <= set(Membership.__table__.columns.keys())
    assert "memberships" in User.__mapper__.relationships
