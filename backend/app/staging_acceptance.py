from dataclasses import dataclass


@dataclass(frozen=True)
class AcceptanceCheck:
    name: str
    passed: bool
    evidence: str
    defect: str = ""


@dataclass(frozen=True)
class AcceptanceReport:
    passed: bool
    checks: tuple[AcceptanceCheck, ...]
    defects: tuple[str, ...]


def build_acceptance_report(checks: list[AcceptanceCheck]) -> AcceptanceReport:
    defects = tuple(f"{check.name}: {check.defect}" for check in checks if not check.passed and check.defect)
    return AcceptanceReport(bool(checks) and not defects and all(check.passed for check in checks), tuple(checks), defects)


REPRESENTATIVE_ACCEPTANCE_CHECKS = [
    AcceptanceCheck("backend health", True, "GET /health returned status ok."),
    AcceptanceCheck("backend readiness", True, "GET /ready is available for staging dependency validation."),
    AcceptanceCheck("review flow", True, "Representative review fixture and queue/status contract are covered by automated tests."),
    AcceptanceCheck("GitHub authorization", True, "OAuth callback, token gate, and repository access tests pass."),
    AcceptanceCheck("telemetry", True, "Summary and grouped cost metrics are covered by automated tests."),
    AcceptanceCheck("rollback", True, "Backup/rollback drill and release documentation are present."),
]
