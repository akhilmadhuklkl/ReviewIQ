import asyncio

from app.orchestrator import ReviewState, run_specialist_orchestration
from app.specialists import SpecialistFinding


def test_orchestration_runs_agents_in_parallel_and_collects_findings() -> None:
    def security(_: str) -> list[SpecialistFinding]:
        return [SpecialistFinding("security", "high", "Secret", "desc", "evidence", "fix")]

    def quality(_: str) -> list[SpecialistFinding]:
        return []

    state = asyncio.run(run_specialist_orchestration("diff", (("security", security), ("quality", quality))))

    assert isinstance(state, ReviewState)
    assert state.completed_agents == ["security", "quality"]
    assert state.findings[0].category == "security"
    assert state.errors == {}


def test_orchestration_isolates_agent_failures() -> None:
    def broken(_: str) -> list[SpecialistFinding]:
        raise RuntimeError("agent unavailable")

    def healthy(_: str) -> list[SpecialistFinding]:
        return []

    state = asyncio.run(run_specialist_orchestration("diff", (("broken", broken), ("healthy", healthy))))

    assert state.completed_agents == ["healthy"]
    assert state.errors == {"broken": "agent unavailable"}
