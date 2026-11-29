from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class ReviewHistoryEntry:
    review_id: int
    repository: str
    author: str
    risk_level: str
    risk_score: int | None
    status: str
    created_at: datetime


def search_review_history(
    entries: list[ReviewHistoryEntry],
    *,
    repository: str | None = None,
    author: str | None = None,
    risk_level: str | None = None,
    page: int = 1,
    page_size: int = 25,
) -> list[ReviewHistoryEntry]:
    if page < 1 or page_size < 1 or page_size > 100:
        raise ValueError("page must be positive and page_size must be between 1 and 100")
    filtered = [
        entry for entry in entries
        if (not repository or entry.repository.lower() == repository.lower())
        and (not author or entry.author.lower() == author.lower())
        and (not risk_level or entry.risk_level.lower() == risk_level.lower())
    ]
    filtered.sort(key=lambda entry: entry.created_at, reverse=True)
    start = (page - 1) * page_size
    return filtered[start:start + page_size]
