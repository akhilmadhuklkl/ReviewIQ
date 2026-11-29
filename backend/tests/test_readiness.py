from app.readiness import DEFAULT_READINESS_CHECKS, ReadinessCheck, build_readiness_scorecard


def test_readiness_scorecard_reports_conditional_operations_gap() -> None:
    scorecard = build_readiness_scorecard(DEFAULT_READINESS_CHECKS)
    assert scorecard.score == 80
    assert scorecard.decision == "conditional"
    assert "staging" in scorecard.gaps[0].lower()


def test_readiness_scorecard_goes_when_all_evidence_passes() -> None:
    checks = [ReadinessCheck("quality", "tests", True, "pass")]
    assert build_readiness_scorecard(checks).decision == "go"
