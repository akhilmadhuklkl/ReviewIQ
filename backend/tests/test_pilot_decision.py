from app.pilot import FeedbackSeverity, FeedbackStatus, PilotFeedback
from app.pilot_decision import decide_pilot_release


def item(severity: FeedbackSeverity, status: FeedbackStatus) -> PilotFeedback:
    return PilotFeedback("F-1", "owner/repo", 1, "Feedback", severity, status)


def test_pilot_decision_approves_clean_pilot() -> None:
    decision = decide_pilot_release([item(FeedbackSeverity.LOW, FeedbackStatus.NEW)], review_failure_rate=0.01, smoke_test_passed=True)
    assert decision.approved is True


def test_pilot_decision_rejects_blockers_and_failures() -> None:
    decision = decide_pilot_release([item(FeedbackSeverity.BLOCKER, FeedbackStatus.TRIAGED)], review_failure_rate=0.2, smoke_test_passed=False)
    assert decision.approved is False
    assert len(decision.reasons) == 3
