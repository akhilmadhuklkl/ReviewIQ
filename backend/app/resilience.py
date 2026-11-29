import asyncio
from collections.abc import Awaitable, Callable
from typing import TypeVar


T = TypeVar("T")


async def run_with_resilience(
    operation: Callable[[], Awaitable[T]],
    *,
    retries: int = 2,
    timeout_seconds: float = 30.0,
    backoff_seconds: float = 0.25,
) -> T:
    last_error: Exception | None = None
    for attempt in range(retries + 1):
        try:
            return await asyncio.wait_for(operation(), timeout=timeout_seconds)
        except asyncio.CancelledError:
            raise
        except Exception as exc:
            last_error = exc
            if attempt >= retries:
                break
            await asyncio.sleep(backoff_seconds * (2**attempt))
    assert last_error is not None
    raise last_error
