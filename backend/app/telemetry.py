from dataclasses import dataclass
from sqlalchemy import select
from sqlalchemy.orm import Session

from .models import ReviewMetric


@dataclass(frozen=True)
class TelemetrySummary:
    review_count: int
    failure_count: int
    total_input_tokens: int
    total_output_tokens: int
    total_estimated_cost_usd: float
    average_latency_ms: float
    total_findings: int
    cost_by_repository: dict[str, float]
    cost_by_organization: dict[str, float]
    cost_by_model: dict[str, float]


def summarize_metrics(metrics: list[ReviewMetric]) -> TelemetrySummary:
    count = len(metrics)
    def grouped(field: str) -> dict[str, float]:
        values: dict[str, float] = {}
        for metric in metrics:
            key = getattr(metric, field, None) or "unknown"
            values[key] = round(values.get(key, 0.0) + metric.estimated_cost_usd, 8)
        return values
    return TelemetrySummary(
        review_count=count,
        failure_count=sum(1 for metric in metrics if metric.failure),
        total_input_tokens=sum(metric.input_tokens for metric in metrics),
        total_output_tokens=sum(metric.output_tokens for metric in metrics),
        total_estimated_cost_usd=round(sum(metric.estimated_cost_usd for metric in metrics), 8),
        average_latency_ms=round(sum(metric.latency_ms for metric in metrics) / count, 2) if count else 0.0,
        total_findings=sum(metric.finding_count for metric in metrics),
        cost_by_repository=grouped("repository"),
        cost_by_organization=grouped("organization"),
        cost_by_model=grouped("model"),
    )


def get_telemetry_summary(db: Session) -> TelemetrySummary:
    return summarize_metrics(list(db.scalars(select(ReviewMetric)).all()))
