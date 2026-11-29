import asyncio
from pathlib import Path

from app.integrated_review import run_integrated_review
from app.schemas import ReviewSummary


def test_sample_pull_request_runs_through_integrated_pipeline(monkeypatch) -> None:
    diff = Path(__file__).parent.joinpath("fixtures", "sample_pr.diff").read_text()

    async def fake_ai_review(review_input: str) -> ReviewSummary:
        assert "PULL REQUEST DIFF" in review_input
        return ReviewSummary(risk_score=0, risk_level="Low", summary="Sample PR reviewed")

    monkeypatch.setattr("app.integrated_review.review_diff", fake_ai_review)
    result = asyncio.run(run_integrated_review(diff, {"AGENTS.md": "Never commit secrets. Add tests for changed behavior."}))

    assert result.summary.risk_score > 0
    assert result.summary.risk_level in {"Medium", "High", "Critical"}
    assert any(item.title == "Potential hardcoded secret" for item in result.summary.findings)
    assert any(item.title == "Dynamic eval usage" for item in result.summary.findings)
    assert result.verification
    assert result.metrics.finding_count == len(result.summary.findings)


def test_sample_pipeline_preserves_repository_guidance(monkeypatch) -> None:
    captured: list[str] = []

    async def fake_ai_review(review_input: str) -> ReviewSummary:
        captured.append(review_input)
        return ReviewSummary(risk_score=0, risk_level="Low", summary="Reviewed")

    monkeypatch.setattr("app.integrated_review.review_diff", fake_ai_review)
    asyncio.run(run_integrated_review("+print('change')", {"CONTRIBUTING.md": "Run tests before merging."}))
    assert "Run tests before merging." in captured[0]
