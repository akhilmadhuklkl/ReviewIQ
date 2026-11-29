from app.quality_benchmark import BenchmarkCase, BenchmarkFinding, evaluate_benchmark


def test_quality_benchmark_reports_precision_recall_and_f1() -> None:
    cases = [BenchmarkCase("eval-001", "diff", (BenchmarkFinding("security", "Dynamic eval usage", "app.py"),))]
    report = evaluate_benchmark(cases, {"eval-001": [BenchmarkFinding("security", "Dynamic eval usage", "app.py"), BenchmarkFinding("quality", "Noise", "app.py")]})
    assert report.cases == 1
    assert (report.true_positives, report.false_positives, report.false_negatives) == (1, 1, 0)
    assert report.precision == 0.5
    assert report.recall == 1.0
    assert round(report.f1, 3) == 0.667


def test_quality_benchmark_counts_missing_expected_findings() -> None:
    case = BenchmarkCase("eval-002", "diff", (BenchmarkFinding("security", "Dynamic eval usage", "app.py"),))
    report = evaluate_benchmark([case], {"eval-002": []})
    assert (report.true_positives, report.false_positives, report.false_negatives) == (0, 0, 1)
