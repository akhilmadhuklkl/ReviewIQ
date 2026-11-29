from collections import Counter, defaultdict
from dataclasses import dataclass


@dataclass(frozen=True)
class TeamReview:
    reviewer: str
    repository: str
    findings: int
    resolved_findings: int


@dataclass(frozen=True)
class TeamInsightsReport:
    review_count: int
    findings: int
    resolved_findings: int
    resolution_rate: float
    by_reviewer: dict[str, dict[str, float]]
    by_repository: dict[str, dict[str, float]]


def _aggregate(items: list[TeamReview], key: str) -> dict[str, dict[str, float]]:
    totals: defaultdict[str, list[int]] = defaultdict(lambda: [0, 0, 0])
    for item in items:
        bucket = getattr(item, key)
        totals[bucket][0] += 1
        totals[bucket][1] += item.findings
        totals[bucket][2] += item.resolved_findings
    return {name: {"reviews": values[0], "findings": values[1], "resolved_findings": values[2], "resolution_rate": round(values[2] / values[1], 4) if values[1] else 0.0} for name, values in sorted(totals.items())}


def build_team_insights(items: list[TeamReview]) -> TeamInsightsReport:
    findings = sum(item.findings for item in items)
    resolved = sum(item.resolved_findings for item in items)
    return TeamInsightsReport(len(items), findings, resolved, round(resolved / findings, 4) if findings else 0.0, _aggregate(items, "reviewer"), _aggregate(items, "repository"))
