import asyncio
import httpx

from app.integrations.gemini import GeminiClient


def test_gemini_client_falls_back_to_next_model(monkeypatch) -> None:
    calls: list[str] = []
    client = GeminiClient()

    async def fake_model(prompt: str, model: str, max_output_tokens: int | None = None) -> str:
        calls.append(model)
        if model == "primary":
            raise httpx.HTTPStatusError("not found", request=httpx.Request("POST", "https://example.test"), response=httpx.Response(404))
        return "ok"

    monkeypatch.setattr(client, "_generate_model", fake_model)
    monkeypatch.setattr("app.integrations.gemini.settings.gemini_api_key", "configured")
    monkeypatch.setattr("app.integrations.gemini.settings.llm_model", "primary")
    monkeypatch.setattr("app.integrations.gemini.settings.llm_fallback_models", "fallback")
    monkeypatch.setattr("app.integrations.gemini.run_with_resilience", lambda operation, **_: operation())
    assert asyncio.run(client.generate("prompt")) == "ok"
    assert calls == ["primary", "fallback"]
