import asyncio

import pytest

from app.resilience import run_with_resilience


def test_resilience_retries_and_recovers(monkeypatch) -> None:
    attempts = 0

    async def operation() -> str:
        nonlocal attempts
        attempts += 1
        if attempts < 3:
            raise RuntimeError("temporary provider failure")
        return "ok"

    async def no_wait(_: float) -> None:
        return None

    monkeypatch.setattr("app.resilience.asyncio.sleep", no_wait)
    assert asyncio.run(run_with_resilience(operation, retries=2)) == "ok"
    assert attempts == 3


def test_resilience_raises_after_retry_budget(monkeypatch) -> None:
    async def operation() -> str:
        raise RuntimeError("permanent failure")

    async def no_wait(_: float) -> None:
        return None

    monkeypatch.setattr("app.resilience.asyncio.sleep", no_wait)
    with pytest.raises(RuntimeError, match="permanent failure"):
        asyncio.run(run_with_resilience(operation, retries=1))


def test_resilience_enforces_timeout() -> None:
    async def operation() -> str:
        await asyncio.sleep(0.05)
        return "late"

    with pytest.raises(asyncio.TimeoutError):
        asyncio.run(run_with_resilience(operation, retries=0, timeout_seconds=0.001))
