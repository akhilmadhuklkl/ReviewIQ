from collections import Counter, defaultdict
from dataclasses import dataclass


@dataclass(frozen=True)
class IntelligenceReview:
    repository: str
    risk_score: int
    finding_titles: tuple[str, ...]


@dataclass(frozen=True)
class RecurringRisk:
    title: str
    occurrences: int
    repositories: tuple[str, ...]


@dataclass(frozen=True)
class RepositoryRiskInsight:
    repository: str
    reviews: int
    average_risk_score: float
    recurring_risks: tuple[RecurringRisk, ...]


def _normalize(title: str) -> str:
    return " ".join(title.strip().lower().split())


def build_repository_insights(reviews: list[IntelligenceReview], *, minimum_occurrences: int = 2) -> list[RepositoryRiskInsight]:
    if minimum_occurrences < 1:
        raise ValueError("minimum_occurrences must be positive")
    grouped: defaultdict[str, list[IntelligenceReview]] = defaultdict(list)
    for review in reviews:
        grouped[review.repository].append(review)
    insights: list[RepositoryRiskInsight] = []
    for repository, items in sorted(grouped.items()):
        occurrences: Counter[str] = Counter()
        sources: defaultdict[str, set[str]] = defaultdict(set)
        for item in items:
            for title in set(_normalize(title) for title in item.finding_titles):
                occurrences[title] += 1
                sources[title].add(repository)
        recurring = tuple(RecurringRisk(title, count, tuple(sorted(sources[title]))) for title, count in sorted(occurrences.items()) if count >= minimum_occurrences)
        insights.append(RepositoryRiskInsight(repository, len(items), round(sum(item.risk_score for item in items) / len(items), 2), recurring))
    return insights
