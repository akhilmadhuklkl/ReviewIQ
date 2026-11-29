from dataclasses import dataclass
import httpx

from .integrations.github import GITHUB_API
from .schemas import Finding
from .verification import VerificationResult


@dataclass(frozen=True)
class ReviewComment:
    body: str
    path: str | None = None
    line: int | None = None
    side: str = "RIGHT"


def format_comment(finding: Finding) -> ReviewComment:
    body = f"**{finding.severity.upper()} — {finding.title}**\n\n{finding.description}\n\n**Evidence:** {finding.evidence}\n\n**Recommendation:** {finding.recommendation}"
    return ReviewComment(body=body, path=finding.file_path, line=finding.end_line or finding.start_line)


def format_review_comments(findings: list[Finding]) -> list[ReviewComment]:
    return [format_comment(finding) for finding in findings if finding.file_path]


def format_verified_comments(findings: list[Finding], verification: list[VerificationResult]) -> list[ReviewComment]:
    verified_titles = {result.finding.title for result in verification if result.verified}
    return format_review_comments([finding for finding in findings if finding.title in verified_titles])


async def publish_review_comments(
    access_token: str,
    owner: str,
    repo: str,
    pull_request_number: int,
    findings: list[Finding],
    *,
    approved: bool = False,
    dry_run: bool = True,
) -> list[dict]:
    comments = format_review_comments(findings)
    payloads = [{"body": item.body, "path": item.path, "line": item.line, "side": item.side} for item in comments]
    if dry_run or not approved:
        return [{"status": "planned", "payload": payload} for payload in payloads]
    headers = {"Accept": "application/vnd.github+json", "Authorization": f"Bearer {access_token}"}
    url = f"{GITHUB_API}/repos/{owner}/{repo}/pulls/{pull_request_number}/comments"
    async with httpx.AsyncClient(timeout=30) as client:
        results = []
        for payload in payloads:
            response = await client.post(url, json=payload, headers=headers)
            response.raise_for_status()
            results.append({"status": "published", "id": response.json().get("id")})
        return results


async def publish_verified_review_comments(
    access_token: str,
    owner: str,
    repo: str,
    pull_request_number: int,
    findings: list[Finding],
    verification: list[VerificationResult],
    *,
    approved: bool = False,
    dry_run: bool = True,
) -> list[dict]:
    comments = format_verified_comments(findings, verification)
    payloads = [{"body": item.body, "path": item.path, "line": item.line, "side": item.side} for item in comments]
    if dry_run or not approved:
        return [{"status": "planned", "payload": payload, "reason": "explicit approval and dry_run=false are required to publish"} for payload in payloads]
    return await publish_review_comments(access_token, owner, repo, pull_request_number, findings, approved=approved, dry_run=dry_run)
