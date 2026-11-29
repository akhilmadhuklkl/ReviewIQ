from sqlalchemy import select
from sqlalchemy.orm import Session

from .models import Membership, Organization, User
from .teams import Permission, Role, require_permission


def create_organization(db: Session, name: str, owner: User) -> Organization:
    organization = Organization(name=name, created_by_user_id=owner.id)
    db.add(organization)
    db.flush()
    db.add(Membership(organization_id=organization.id, user_id=owner.id, role=Role.OWNER.value))
    db.commit()
    db.refresh(organization)
    return organization


def add_member(db: Session, organization: Organization, actor: Membership, user: User, role: Role) -> Membership:
    require_permission(type("MembershipView", (), {"role": Role(actor.role)})(), Permission.MANAGE_TEAM)
    membership = Membership(organization_id=organization.id, user_id=user.id, role=role.value)
    db.add(membership)
    db.commit()
    db.refresh(membership)
    return membership


def list_user_organizations(db: Session, user_id: int) -> list[Organization]:
    return list(db.scalars(select(Organization).join(Membership).where(Membership.user_id == user_id)).all())


def update_member_role(db: Session, actor: Membership, membership: Membership, role: Role) -> Membership:
    require_permission(type("MembershipView", (), {"role": Role(actor.role)})(), Permission.MANAGE_TEAM)
    membership.role = role.value
    db.commit()
    db.refresh(membership)
    return membership


def remove_member(db: Session, actor: Membership, membership: Membership) -> None:
    require_permission(type("MembershipView", (), {"role": Role(actor.role)})(), Permission.MANAGE_TEAM)
    db.delete(membership)
    db.commit()
