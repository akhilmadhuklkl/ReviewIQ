from dataclasses import dataclass


@dataclass(frozen=True)
class ReadinessCheck:
    area: str
    name: str
    passed: bool
    evidence: str
    gap: str = ""
    owner: str = "ReviewIQ engineering"


@dataclass(frozen=True)
class ReadinessScorecard:
    score: int
    decision: str
    checks: tuple[ReadinessCheck, ...]
    gaps: tuple[str, ...]


def build_readiness_scorecard(checks: list[ReadinessCheck]) -> ReadinessScorecard:
    if not checks:
        return ReadinessScorecard(0, "no-go", (), ("No readiness evidence supplied.",))
    passed = sum(1 for check in checks if check.passed)
    gaps = tuple(f"{check.area}: {check.gap}" for check in checks if not check.passed and check.gap)
    score = round(passed / len(checks) * 100)
    return ReadinessScorecard(score, "go" if score == 100 else "conditional", tuple(checks), gaps)


DEFAULT_READINESS_CHECKS = [
    ReadinessCheck("reliability", "automated suite", True, "All automated backend tests pass."),
    ReadinessCheck("security", "security baseline", True, "Threat model and security matrix are complete."),
    ReadinessCheck("cost", "cost controls", True, "Token budgets, grouped analytics, and quota checks are available."),
    ReadinessCheck("quality", "review quality", True, "Benchmark evaluator and risk-trend metrics are available."),
    ReadinessCheck("operations", "staging run", False, "Staging evidence is pending.", "Run representative repositories through staging and capture sign-off."),
]
