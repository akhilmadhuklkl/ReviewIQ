from app.risk import assess_risk
from app.schemas import Finding


def test_risk_score_is_deterministic_and_bounded() -> None:
    finding = Finding(category="security", severity="critical", title="Secret", description="Issue", file_path="a.py", evidence="line", recommendation="remove", confidence=0.9)
    assessment = assess_risk(1000, [finding])
    assert assessment.score == 75
    assert assessment.level == "Critical"

