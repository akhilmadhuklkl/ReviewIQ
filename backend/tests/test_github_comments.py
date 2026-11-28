import asyncio

from app.github_comments import format_review_comments, publish_review_comments
from app.schemas import Finding


def finding() -> Finding:
    return Finding(category="security", severity="high", title="Secret", description="Credential may be exposed.", file_path="app.py", start_line=4, evidence="API_KEY assignment", recommendation="Rotate and externalize it.", confidence=0.9)


def test_format_review_comments_creates_github_payload_fields() -> None:
    comment = format_review_comments([finding()])[0]
    assert comment.path == "app.py"
    assert comment.line == 4
    assert "Recommendation" in comment.body


def test_publish_defaults_to_dry_run_and_requires_approval() -> None:
    results = asyncio.run(publish_review_comments("token", "owner", "repo", 1, [finding()]))
    assert results[0]["status"] == "planned"
    assert results[0]["payload"]["path"] == "app.py"
