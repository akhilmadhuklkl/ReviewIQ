import pytest

from app.enterprise_security import EnterpriseDataPolicy, SSOProtocol, SSOProviderConfig, create_audit_record, verify_audit_chain


def test_sso_and_data_policy_validate() -> None:
    SSOProviderConfig("org-1", SSOProtocol.OIDC, "https://issuer.example", "client").validate()
    EnterpriseDataPolicy(retention_days=30, audit_retention_days=365).validate()


def test_audit_records_form_a_verifiable_chain() -> None:
    first = create_audit_record("org", "user", "login", "sso")
    second = create_audit_record("org", "user", "export", "review", first.record_hash)
    assert verify_audit_chain([first, second]) is True
    assert verify_audit_chain([first, create_audit_record("org", "user", "delete", "review", "bad")]) is False


def test_invalid_enterprise_policy_is_rejected() -> None:
    with pytest.raises(ValueError):
        EnterpriseDataPolicy(retention_days=400, audit_retention_days=30).validate()
