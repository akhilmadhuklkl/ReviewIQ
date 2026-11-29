from dataclasses import dataclass

from .pilot import FeedbackSeverity, FeedbackStatus, PilotFeedback


@dataclass(frozen=True)
class PilotDecision:
    approved: bool
    reasons: tuple[str, ...]


def decide_pilot_release(
    feedback: list[PilotFeedback],
    *,
    review_failure_rate: float,
    smoke_test_passed: bool,
    max_failure_rate: float = 0.05,
) -> PilotDecision:
    reasons: list[str] = []
    blockers = [item for item in feedback if item.severity == FeedbackSeverity.BLOCKER and item.status != FeedbackStatus.RESOLVED]
    high_open = [item for item in feedback if item.severity == FeedbackSeverity.HIGH and item.status not in {FeedbackStatus.RESOLVED, FeedbackStatus.WONT_FIX}]
    if blockers:
        reasons.append(f"{len(blockers)} unresolved blocker feedback item(s).")
    if high_open:
        reasons.append(f"{len(high_open)} high-severity feedback item(s) lack resolution or acceptance.")
    if review_failure_rate > max_failure_rate:
        reasons.append(f"Review failure rate {review_failure_rate:.1%} exceeds {max_failure_rate:.1%}.")
    if not smoke_test_passed:
        reasons.append("Pilot smoke test did not pass.")
    return PilotDecision(approved=not reasons, reasons=tuple(reasons or ["Pilot exit criteria passed."]))
