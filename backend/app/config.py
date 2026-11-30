from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


PROJECT_ROOT = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    app_env: str = "development"
    app_secret_key: str = "local-only-change-me"
    api_base_url: str = "http://localhost:8000"
    frontend_url: str = "http://localhost:5173"
    database_url: str = "postgresql://reviewiq:reviewiq@localhost:5432/reviewiq"
    redis_url: str = "redis://127.0.0.1:6379/0"
    github_client_id: str = ""
    github_client_secret: str = ""
    github_webhook_secret: str = ""
    github_app_id: str = ""
    github_app_client_id: str = ""
    llm_provider: str = "gemini"
    llm_model: str = "gemini-3.1-flash-lite"
    llm_fallback_models: str = "gemini-3.5-flash"
    llm_max_input_tokens: int = 12000
    llm_max_output_tokens: int = 2048
    cache_ttl_seconds: int = 300
    cache_max_entries: int = 256
    gemini_api_key: str = ""

    model_config = SettingsConfigDict(env_file=PROJECT_ROOT / ".env", extra="ignore")


settings = Settings()

