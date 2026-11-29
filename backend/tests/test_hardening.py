from app.hardening import hardening_ready, run_hardening_checks


def test_production_hardening_passes_with_secure_configuration() -> None:
    checks = run_hardening_checks(app_env="production", app_secret_key="strong-secret", database_url="postgresql+ssl://db", github_webhook_secret="webhook", allowed_origins=["https://reviewiq.example"])
    assert hardening_ready(checks)


def test_production_hardening_rejects_unsafe_configuration() -> None:
    checks = run_hardening_checks(app_env="production", app_secret_key="local-only-change-me", database_url="postgresql://db", github_webhook_secret="", allowed_origins=["*"])
    assert not hardening_ready(checks)
    assert {check.name for check in checks if not check.passed} == {"application secret", "database transport", "webhook authentication", "restricted CORS"}


def test_development_allows_local_database_transport() -> None:
    checks = run_hardening_checks(app_env="development", app_secret_key="local", database_url="postgresql://localhost", github_webhook_secret="secret", allowed_origins=["http://localhost:5174"])
    assert hardening_ready(checks)
