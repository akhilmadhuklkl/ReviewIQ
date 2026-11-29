from datetime import datetime, timezone

from app.risk_trends import RiskTrendEntry, build_risk_trends


def test_risk_trends_aggregate_daily_scores_and_categories() -> None:
    report = build_risk_trends([
        RiskTrendEntry(datetime(2026, 2, 1, 9, tzinfo=timezone.utc), 80, "High", ("security", "quality")),
        RiskTrendEntry(datetime(2026, 2, 1, 10, tzinfo=timezone.utc), 40, "Medium", ("security",)),
        RiskTrendEntry(datetime(2026, 2, 2, 10, tzinfo=timezone.utc), 20, "Low", ("quality",)),
    ])
    assert report.score_by_day == {"2026-02-01": 60.0, "2026-02-02": 20.0}
    assert report.category_counts == {"quality": 2, "security": 2}
    assert report.level_counts == {"high": 1, "low": 1, "medium": 1}


def test_empty_risk_trends_are_zeroed() -> None:
    report = build_risk_trends([])
    assert report.score_by_day == {}
    assert report.category_counts == {}
