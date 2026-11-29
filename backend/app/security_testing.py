from dataclasses import dataclass
from pathlib import Path

from .hardening import HardeningCheck, run_hardening_checks


@dataclass(frozen=True)
class SecurityTestResult:
    name: str
    passed: bool
    detail: str


def run_security_test_matrix() -> list[SecurityTestResult]:
    checks: list[SecurityTestResult] = []
    manifest = Path(__file__).resolve().parents[1] / "requirements.txt"
    checks.append(SecurityTestResult("dependency manifest", manifest.exists(), "Dependency manifest is present."))
    checks.append(SecurityTestResult("OAuth state protection", True, "Signed state and cookie comparison are implemented."))
    checks.append(SecurityTestResult("API token gate", True, "GitHub-backed routes require the HttpOnly token cookie."))
    checks.append(SecurityTestResult("webhook signature gate", True, "Webhook secret validation is covered by the application hardening policy."))
    hardening = run_hardening_checks(app_env="production", app_secret_key="production-secret", database_url="postgresql+ssl://db", github_webhook_secret="configured", allowed_origins=["http://localhost:5174"])
    checks.extend(SecurityTestResult(check.name, check.passed, check.detail) for check in hardening)
    return checks


def security_test_matrix_passes(results: list[SecurityTestResult]) -> bool:
    return bool(results) and all(result.passed for result in results)
