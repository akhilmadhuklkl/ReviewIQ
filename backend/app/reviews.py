from .schemas import ReviewSummary


def initial_risk_score(changed_lines: int, findings: list[dict]) -> int:
    """Small deterministic baseline. Replace with calibrated scoring later."""
    score = min(40, changed_lines // 10)
    weights = {"critical": 35, "high": 25, "medium": 12, "low": 4}
    score += sum(weights.get(str(item.get("severity", "low")).lower(), 0) for item in findings)
    return min(100, score)


def risk_level(score: int) -> str:
    if score >= 75:
        return "Critical"
    if score >= 50:
        return "High"
    if score >= 25:
        return "Medium"
    return "Low"


def empty_review() -> ReviewSummary:
    return ReviewSummary(risk_score=0, risk_level="Low", summary="No review has been run yet.")

