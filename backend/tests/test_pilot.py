from app.pilot import FeedbackSeverity, FeedbackStatus, PilotFeedback, prioritize_feedback, triage_feedback


def feedback(feedback_id: str, severity: FeedbackSeverity) -> PilotFeedback:
    return PilotFeedback(feedback_id, "owner/repo", 1, "Issue", severity)


def test_triage_promotes_high_priority_feedback() -> None:
    result = triage_feedback(feedback("F-1", FeedbackSeverity.HIGH))
    assert result.status == FeedbackStatus.TRIAGED


def test_prioritize_feedback_orders_blockers_first() -> None:
    result = prioritize_feedback([feedback("F-2", FeedbackSeverity.LOW), feedback("F-1", FeedbackSeverity.BLOCKER), feedback("F-3", FeedbackSeverity.HIGH)])
    assert [item.feedback_id for item in result] == ["F-1", "F-3", "F-2"]
