from app.observability import MetricsCollector


def test_metrics_include_correlation_latency_tokens_and_cost() -> None:
    collector = MetricsCollector()
    correlation_id, started_at, started_at_utc = collector.start()
    metrics = collector.record(correlation_id, started_at, "a" * 40, "b" * 20, finding_count=2, cost_per_million_tokens=1.5)
    assert metrics.correlation_id == correlation_id
    assert metrics.latency_ms >= 0
    assert metrics.input_tokens == 10
    assert metrics.output_tokens == 5
    assert metrics.estimated_cost_usd == 0.0000225
    assert started_at_utc.tzinfo is not None


def test_metrics_capture_failures_and_snapshot() -> None:
    collector = MetricsCollector()
    correlation_id, started_at, _ = collector.start()
    collector.record(correlation_id, started_at, "input", failure=True)
    snapshot = collector.snapshot()
    assert snapshot[0]["failure"] is True
