from datetime import datetime, timezone

import pytest

from app.review_history import ReviewHistoryEntry, search_review_history


def entries() -> list[ReviewHistoryEntry]:
    return [
        ReviewHistoryEntry(1, "acme/demo", "alice", "high", 80, "completed", datetime(2026, 1, 2, tzinfo=timezone.utc)),
        ReviewHistoryEntry(2, "acme/other", "bob", "low", 10, "completed", datetime(2026, 1, 3, tzinfo=timezone.utc)),
        ReviewHistoryEntry(3, "acme/demo", "alice", "medium", 40, "completed", datetime(2026, 1, 4, tzinfo=timezone.utc)),
    ]


def test_history_filters_and_paginates_newest_first() -> None:
    result = search_review_history(entries(), repository="ACME/DEMO", author="alice", page=1, page_size=1)
    assert [item.review_id for item in result] == [3]
    assert search_review_history(entries(), risk_level="high")[0].review_id == 1


def test_history_rejects_invalid_paging() -> None:
    with pytest.raises(ValueError):
        search_review_history(entries(), page=0)
