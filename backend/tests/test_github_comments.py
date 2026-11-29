import asyncio

from app.github_comments import format_review_comments, format_verified_comments, publish_review_comments, publish_verified_review_comments
from app.schemas import Finding
from app.specialists import SpecialistFinding
from app.verification import verify_finding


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


def test_comment_gate_excludes_unverified_findings() -> None:
    verified = verify_finding(SpecialistFinding("security", "high", "Secret", "Credential may be exposed.", "API_KEY assignment", "Rotate it."))
    unrelated = Finding(category="quality", severity="low", title="Other", description="Other issue.", file_path="app.py", start_line=5, evidence="evidence", recommendation="fix", confidence=0.7)
    comments = format_verified_comments([finding(), unrelated], [verified])
    assert len(comments) == 1
    assert "Secret" in comments[0].body


def test_verified_comment_gate_stays_in_dry_run_without_explicit_approval() -> None:
    verified = verify_finding(SpecialistFinding("security", "high", "Secret", "Credential may be exposed.", "API_KEY assignment", "Rotate it."))
    results = asyncio.run(publish_verified_review_comments("token", "owner", "repo", 1, [finding()], [verified]))
    assert results[0]["status"] == "planned"
