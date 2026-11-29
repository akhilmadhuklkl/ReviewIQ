from dataclasses import dataclass
from enum import StrEnum


class FeedbackSeverity(StrEnum):
    BLOCKER = "blocker"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class FeedbackStatus(StrEnum):
    NEW = "new"
    TRIAGED = "triaged"
    RESOLVED = "resolved"
    WONT_FIX = "wont_fix"


@dataclass(frozen=True)
class PilotFeedback:
    feedback_id: str
    repository: str
    user_id: int
    summary: str
    severity: FeedbackSeverity
    status: FeedbackStatus = FeedbackStatus.NEW
    reproduction: str = ""
    expected: str = ""
    actual: str = ""


def triage_feedback(item: PilotFeedback) -> PilotFeedback:
    if item.severity in {FeedbackSeverity.BLOCKER, FeedbackSeverity.HIGH}:
        return PilotFeedback(**{**item.__dict__, "status": FeedbackStatus.TRIAGED})
    return item


def prioritize_feedback(items: list[PilotFeedback]) -> list[PilotFeedback]:
    rank = {FeedbackSeverity.BLOCKER: 0, FeedbackSeverity.HIGH: 1, FeedbackSeverity.MEDIUM: 2, FeedbackSeverity.LOW: 3}
    return sorted(items, key=lambda item: (rank[item.severity], item.feedback_id))
