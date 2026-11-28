from dataclasses import dataclass, field
import asyncio
from collections.abc import Callable

from .specialists import SpecialistFinding, coverage_agent, quality_agent, security_agent


SpecialistAgent = Callable[[str], list[SpecialistFinding]]


@dataclass
class ReviewState:
    diff: str
    findings: list[SpecialistFinding] = field(default_factory=list)
    completed_agents: list[str] = field(default_factory=list)
    errors: dict[str, str] = field(default_factory=dict)


DEFAULT_AGENTS: tuple[tuple[str, SpecialistAgent], ...] = (
    ("security", security_agent),
    ("quality", quality_agent),
    ("coverage", coverage_agent),
)


async def run_specialist_orchestration(
    diff: str,
    agents: tuple[tuple[str, SpecialistAgent], ...] = DEFAULT_AGENTS,
) -> ReviewState:
    state = ReviewState(diff=diff)

    async def run_one(name: str, agent: SpecialistAgent) -> tuple[str, list[SpecialistFinding] | None, str | None]:
        try:
            findings = await asyncio.to_thread(agent, diff)
            return name, findings, None
        except Exception as exc:  # noqa: BLE001 - isolate one agent failure from the review
            return name, None, str(exc)

    results = await asyncio.gather(*(run_one(name, agent) for name, agent in agents))
    for name, findings, error in results:
        if error is not None:
            state.errors[name] = error
            continue
        state.completed_agents.append(name)
        state.findings.extend(findings or [])
    return state
