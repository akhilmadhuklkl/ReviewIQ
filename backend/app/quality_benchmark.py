from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class BenchmarkFinding:
    category: str
    title: str
    file_path: str


@dataclass(frozen=True)
class BenchmarkCase:
    case_id: str
    diff: str
    expected: tuple[BenchmarkFinding, ...]


@dataclass(frozen=True)
class BenchmarkReport:
    cases: int
    true_positives: int
    false_positives: int
    false_negatives: int
    precision: float
    recall: float
    f1: float


def _key(item: object) -> tuple[str, str, str]:
    return (
        str(getattr(item, "category", "")).strip().lower(),
        str(getattr(item, "title", "")).strip().lower(),
        str(getattr(item, "file_path", "")).strip(),
    )


def evaluate_case(expected: Iterable[BenchmarkFinding], predicted: Iterable[object]) -> tuple[int, int, int]:
    expected_keys = {_key(item) for item in expected}
    predicted_keys = {_key(item) for item in predicted}
    true_positives = len(expected_keys & predicted_keys)
    return true_positives, len(predicted_keys - expected_keys), len(expected_keys - predicted_keys)


def evaluate_benchmark(cases: Iterable[BenchmarkCase], predictions: dict[str, Iterable[object]]) -> BenchmarkReport:
    totals = [0, 0, 0]
    case_list = list(cases)
    for case in case_list:
        result = evaluate_case(case.expected, predictions.get(case.case_id, []))
        totals = [left + right for left, right in zip(totals, result)]
    tp, fp, fn = totals
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return BenchmarkReport(len(case_list), tp, fp, fn, precision, recall, f1)
