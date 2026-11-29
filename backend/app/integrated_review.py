from dataclasses import dataclass

from .observability import ReviewMetrics, collector
from .repository_context import append_context_to_diff, build_repository_context
from .reviewer import review_diff
from .risk import apply_deterministic_risk
from .schemas import Finding, ReviewSummary
from .specialists import SpecialistFinding, run_specialists
from .static_analysis import StaticAnalysisFinding, run_static_analysis
from .verification import VerificationResult, verify_findings
from .config import settings


@dataclass(frozen=True)
class IntegratedReviewResult:
    summary: ReviewSummary
    specialist_findings: list[SpecialistFinding]
    static_findings: list[StaticAnalysisFinding]
    verification: list[VerificationResult]
    metrics: ReviewMetrics


def _specialist_to_finding(item: SpecialistFinding) -> Finding:
    return Finding(category=item.category, severity=item.severity, title=item.title, description=item.description, file_path="diff", evidence=item.evidence, recommendation=item.recommendation, confidence=0.9 if item.severity in {"high", "critical"} else 0.75)


def _static_to_finding(item: StaticAnalysisFinding) -> Finding:
    return Finding(category=item.category, severity=item.severity, title=item.title, description=f"Detected by {item.tool}.", file_path=item.file_path, evidence=item.evidence, recommendation=item.recommendation, confidence=0.9 if item.severity in {"high", "critical"} else 0.75)


async def run_integrated_review(diff: str, repository_files: dict[str, str] | None = None, repository: str | None = None, organization: str | None = None) -> IntegratedReviewResult:
    correlation_id, started_at, _ = collector.start()
    context = build_repository_context(repository_files or {})
    review_input = append_context_to_diff(diff, context)
    summary = await review_diff(review_input)
    specialist_findings = run_specialists(diff)
    static_findings = run_static_analysis(diff)
    verification = verify_findings(specialist_findings)
    verified_specialists = [_specialist_to_finding(result.finding) for result in verification if result.verified]
    normalized_static = [_static_to_finding(item) for item in static_findings]
    summary.findings.extend(verified_specialists + normalized_static)
    changed_lines = sum(1 for line in diff.splitlines() if line.startswith("+") and not line.startswith("+++"))
    apply_deterministic_risk(summary, changed_lines)
    metrics = collector.record(correlation_id, started_at, review_input, summary.summary, len(summary.findings), repository=repository, organization=organization, model=settings.llm_model)
    return IntegratedReviewResult(summary, specialist_findings, static_findings, verification, metrics)
