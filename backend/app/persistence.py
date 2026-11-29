from sqlalchemy.orm import Session

from .integrated_review import IntegratedReviewResult
from .models import Finding, FindingVerification, ReviewMetric


def persist_integrated_review(db: Session, review_id: int, result: IntegratedReviewResult) -> ReviewMetric:
    for item in result.summary.findings:
        finding = Finding(review_id=review_id, category=item.category, severity=item.severity, title=item.title, file_path=item.file_path, start_line=item.start_line, evidence=item.evidence, recommendation=item.recommendation, confidence=item.confidence)
        db.add(finding)
        db.flush()
        db.add(FindingVerification(finding_id=finding.id, verified=True, confidence=item.confidence, reason="Included in integrated review output."))
    metric = result.metrics
    stored_metric = ReviewMetric(review_id=review_id, correlation_id=metric.correlation_id, latency_ms=metric.latency_ms, input_tokens=metric.input_tokens, output_tokens=metric.output_tokens, estimated_cost_usd=metric.estimated_cost_usd, finding_count=metric.finding_count, failure=metric.failure, repository=metric.repository, organization=metric.organization, model=metric.model)
    db.add(stored_metric)
    db.commit()
    return stored_metric
