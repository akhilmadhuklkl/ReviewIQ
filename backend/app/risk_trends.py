from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import date, datetime


@dataclass(frozen=True)
class RiskTrendEntry:
    created_at: datetime
    risk_score: int
    risk_level: str
    categories: tuple[str, ...]


@dataclass(frozen=True)
class RiskTrendReport:
    score_by_day: dict[str, float]
    category_counts: dict[str, int]
    level_counts: dict[str, int]


def build_risk_trends(entries: list[RiskTrendEntry]) -> RiskTrendReport:
    scores: defaultdict[date, list[int]] = defaultdict(list)
    categories: Counter[str] = Counter()
    levels: Counter[str] = Counter()
    for entry in entries:
        scores[entry.created_at.date()].append(entry.risk_score)
        categories.update(entry.categories)
        levels[entry.risk_level.lower()] += 1
    return RiskTrendReport(
        score_by_day={day.isoformat(): round(sum(values) / len(values), 2) for day, values in sorted(scores.items())},
        category_counts=dict(sorted(categories.items())),
        level_counts=dict(sorted(levels.items())),
    )
