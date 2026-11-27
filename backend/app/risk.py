from dataclasses import dataclass

from .schemas import Finding, ReviewSummary


SEVERITY_WEIGHTS = {"critical": 35, "high": 25, "medium": 12, "low": 4}


@dataclass(frozen=True)
class RiskAssessment:
    score: int
    level: str
    explanation: str


def assess_risk(changed_lines: int, findings: list[Finding]) -> RiskAssessment:
    size_component = min(40, max(changed_lines, 0) // 10)
    finding_component = sum(SEVERITY_WEIGHTS.get(item.severity.lower(), 0) for item in findings)
    score = min(100, size_component + finding_component)
    if score >= 75:
        level = "Critical"
    elif score >= 50:
        level = "High"
    elif score >= 25:
        level = "Medium"
    else:
        level = "Low"
    reasons = [f"{len(findings)} finding(s)", f"{changed_lines} changed line(s)"]
    return RiskAssessment(score, level, "Risk is based on " + " and ".join(reasons) + ".")


def apply_deterministic_risk(summary: ReviewSummary, changed_lines: int) -> ReviewSummary:
    assessment = assess_risk(changed_lines, summary.findings)
    summary.risk_score = assessment.score
    summary.risk_level = assessment.level
    summary.summary = f"{summary.summary.rstrip()} {assessment.explanation}"
    return summary

