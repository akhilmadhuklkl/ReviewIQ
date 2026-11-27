from app.reviews import initial_risk_score, risk_level


def test_risk_score_is_bounded() -> None:
    score = initial_risk_score(1000, [{"severity": "critical"}, {"severity": "high"}])
    assert score == 100
    assert risk_level(score) == "Critical"

