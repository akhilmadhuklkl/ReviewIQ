import httpx
import hashlib

from ..cache import TTLCache

from ..resilience import run_with_resilience
from ..config import settings

_response_cache: TTLCache[str] = TTLCache(ttl_seconds=settings.cache_ttl_seconds, max_entries=settings.cache_max_entries)


class GeminiClient:
    def __init__(self) -> None:
        self.base_url = "https://generativelanguage.googleapis.com/v1beta/models"

    async def generate(self, prompt: str, max_output_tokens: int | None = None) -> str:
        if not settings.gemini_api_key:
            raise RuntimeError("GEMINI_API_KEY is not configured")
        cache_key = hashlib.sha256(f"{settings.llm_model}:{max_output_tokens}:{prompt}".encode()).hexdigest()
        cached = _response_cache.get(cache_key)
        if cached is not None:
            return cached
        models = [settings.llm_model] + [item.strip() for item in settings.llm_fallback_models.split(",") if item.strip() and item.strip() != settings.llm_model]
        errors: list[str] = []
        for model in models:
            try:
                result = await run_with_resilience(lambda: self._generate_model(prompt, model, max_output_tokens), retries=1, timeout_seconds=60)
                _response_cache.set(cache_key, result)
                return result
            except (httpx.HTTPError, KeyError, IndexError, RuntimeError) as exc:
                errors.append(f"{model}: {type(exc).__name__}")
        raise RuntimeError("All configured AI models failed: " + ", ".join(errors))

    async def _generate_model(self, prompt: str, model: str, max_output_tokens: int | None = None) -> str:
        url = f"{self.base_url}/{model}:generateContent"
        payload = {"contents": [{"parts": [{"text": prompt}]}]}
        if max_output_tokens:
            payload["generationConfig"] = {"maxOutputTokens": max_output_tokens}
        async with httpx.AsyncClient(timeout=60) as client:
            response = await client.post(url, params={"key": settings.gemini_api_key}, json=payload)
            response.raise_for_status()
            data = response.json()
        return data["candidates"][0]["content"]["parts"][0]["text"]


def invalidate_provider_response_cache() -> None:
    _response_cache.invalidate()

