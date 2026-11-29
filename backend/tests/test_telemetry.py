from types import SimpleNamespace

from app.telemetry import summarize_metrics


def metric(**values):
    return SimpleNamespace(**values)


def test_telemetry_summary_aggregates_persisted_metrics() -> None:
    summary = summarize_metrics([
        metric(failure=False, input_tokens=100, output_tokens=20, estimated_cost_usd=0.01, latency_ms=200.0, finding_count=3),
        metric(failure=True, input_tokens=50, output_tokens=10, estimated_cost_usd=0.02, latency_ms=400.0, finding_count=1),
    ])
    assert summary.review_count == 2
    assert summary.failure_count == 1
    assert summary.total_input_tokens == 150
    assert summary.total_output_tokens == 30
    assert summary.total_estimated_cost_usd == 0.03
    assert summary.average_latency_ms == 300.0
    assert summary.total_findings == 4


def test_empty_telemetry_summary_is_zeroed() -> None:
    summary = summarize_metrics([])
    assert summary.review_count == 0
    assert summary.average_latency_ms == 0.0
    assert summary.cost_by_model == {}


def test_telemetry_groups_cost_by_dimensions() -> None:
    first = metric(failure=False, input_tokens=1, output_tokens=1, estimated_cost_usd=0.01, latency_ms=1.0, finding_count=0, repository="acme/demo", organization="acme", model="gemini")
    second = metric(failure=False, input_tokens=1, output_tokens=1, estimated_cost_usd=0.02, latency_ms=1.0, finding_count=0, repository="acme/demo", organization="other", model="fallback")
    summary = summarize_metrics([first, second])
    assert summary.cost_by_repository == {"acme/demo": 0.03}
    assert summary.cost_by_organization == {"acme": 0.01, "other": 0.02}
    assert summary.cost_by_model == {"gemini": 0.01, "fallback": 0.02}
