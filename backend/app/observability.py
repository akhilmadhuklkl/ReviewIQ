from dataclasses import dataclass, asdict
from datetime import datetime, timezone
import time
from uuid import uuid4


@dataclass(frozen=True)
class ReviewMetrics:
    correlation_id: str
    latency_ms: float
    input_tokens: int
    output_tokens: int
    estimated_cost_usd: float
    finding_count: int
    failure: bool
    repository: str | None = None
    organization: str | None = None
    model: str | None = None


class MetricsCollector:
    def __init__(self) -> None:
        self._records: list[ReviewMetrics] = []

    def start(self) -> tuple[str, float, datetime]:
        return uuid4().hex, time.perf_counter(), datetime.now(timezone.utc)

    def record(
        self,
        correlation_id: str,
        started_at: float,
        input_text: str,
        output_text: str = "",
        finding_count: int = 0,
        failure: bool = False,
        cost_per_million_tokens: float = 0.0,
        repository: str | None = None,
        organization: str | None = None,
        model: str | None = None,
    ) -> ReviewMetrics:
        input_tokens = max(0, len(input_text) // 4)
        output_tokens = max(0, len(output_text) // 4)
        total_tokens = input_tokens + output_tokens
        metrics = ReviewMetrics(correlation_id, round((time.perf_counter() - started_at) * 1000, 2), input_tokens, output_tokens, round(total_tokens / 1_000_000 * cost_per_million_tokens, 8), finding_count, failure, repository, organization, model)
        self._records.append(metrics)
        return metrics

    def snapshot(self) -> list[dict]:
        return [asdict(record) for record in self._records]


collector = MetricsCollector()
