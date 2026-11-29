from dataclasses import dataclass


@dataclass(frozen=True)
class HardeningCheck:
    name: str
    passed: bool
    detail: str


def run_hardening_checks(
    *,
    app_env: str,
    app_secret_key: str,
    database_url: str,
    github_webhook_secret: str,
    allowed_origins: list[str],
) -> list[HardeningCheck]:
    production = app_env.lower() == "production"
    checks = [
        HardeningCheck("application secret", bool(app_secret_key and app_secret_key != "local-only-change-me"), "Configured" if app_secret_key and app_secret_key != "local-only-change-me" else "Replace the development secret."),
        HardeningCheck("database transport", not production or database_url.startswith("postgresql+ssl://"), "TLS database URL configured" if database_url.startswith("postgresql+ssl://") else "Production database should use TLS."),
        HardeningCheck("webhook authentication", bool(github_webhook_secret), "Webhook secret configured" if github_webhook_secret else "Configure webhook signature validation secret."),
        HardeningCheck("restricted CORS", "*" not in allowed_origins, "Origins are explicit" if "*" not in allowed_origins else "Wildcard CORS is not allowed."),
    ]
    return checks


def hardening_ready(checks: list[HardeningCheck]) -> bool:
    return all(check.passed for check in checks)
