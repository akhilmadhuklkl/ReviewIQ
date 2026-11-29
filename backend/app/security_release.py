from dataclasses import dataclass

from .security_testing import SecurityTestResult, security_test_matrix_passes
from .threat_model import threat_model_ready


@dataclass(frozen=True)
class SecurityReleaseDecision:
    decision: str
    blockers: tuple[str, ...]
    accepted_follow_ups: tuple[str, ...]


def assess_security_release(results: list[SecurityTestResult]) -> SecurityReleaseDecision:
    blockers: list[str] = []
    if not threat_model_ready():
        blockers.append("threat model is incomplete")
    if not security_test_matrix_passes(results):
        blockers.append("security test matrix has failures")
    follow_ups = (
        "run dependency scanning and authenticated DAST in CI",
        "connect retention and rotation helpers to production jobs",
        "keep human approval for GitHub comment publishing",
    )
    return SecurityReleaseDecision("go" if not blockers else "no-go", tuple(blockers), follow_ups)
