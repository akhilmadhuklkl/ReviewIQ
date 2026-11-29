from dataclasses import dataclass

from .telemetry import TelemetrySummary


@dataclass(frozen=True)
class CostQuota:
    max_reviews: int | None = None
    max_tokens: int | None = None
    max_cost_usd: float | None = None


@dataclass(frozen=True)
class CostControlStatus:
    allowed: bool
    alerts: tuple[str, ...]


def evaluate_cost_controls(summary: TelemetrySummary, quota: CostQuota) -> CostControlStatus:
    alerts: list[str] = []
    total_tokens = summary.total_input_tokens + summary.total_output_tokens
    if quota.max_reviews is not None and summary.review_count >= quota.max_reviews:
        alerts.append("review quota reached")
    if quota.max_tokens is not None and total_tokens >= quota.max_tokens:
        alerts.append("token quota reached")
    if quota.max_cost_usd is not None and summary.total_estimated_cost_usd >= quota.max_cost_usd:
        alerts.append("spend quota reached")
    return CostControlStatus(allowed=not alerts, alerts=tuple(alerts))
