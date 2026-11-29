import asyncio

from app.integrated_review import run_integrated_review
from app.schemas import ReviewSummary


def test_integrated_review_combines_specialist_and_static_findings(monkeypatch) -> None:
    async def fake_review(diff: str) -> ReviewSummary:
        assert "REPOSITORY GUIDANCE" in diff
        return ReviewSummary(risk_score=0, risk_level="Low", summary="AI review")

    monkeypatch.setattr("app.integrated_review.review_diff", fake_review)
    result = asyncio.run(run_integrated_review("+++ b/app.py\n+value = eval(user_input)", {"AGENTS.md": "Use safe parsing."}))
    assert result.specialist_findings
    assert result.static_findings[0].title == "Dynamic eval usage"
    assert result.summary.findings
    assert result.metrics.correlation_id


def test_integrated_review_keeps_empty_diff_safe(monkeypatch) -> None:
    async def fake_review(diff: str) -> ReviewSummary:
        return ReviewSummary(risk_score=0, risk_level="Low", summary="No changes")

    monkeypatch.setattr("app.integrated_review.review_diff", fake_review)
    result = asyncio.run(run_integrated_review(""))
    assert result.summary.findings == []
    assert result.summary.risk_score == 0
