from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_env: str = "development"
    app_secret_key: str = "local-only-change-me"
    database_url: str = "postgresql://reviewiq:reviewiq@localhost:5432/reviewiq"
    redis_url: str = "redis://localhost:6379/0"
    llm_provider: str = "openai"
    llm_model: str = "replace-with-approved-model"
    llm_api_key: str = ""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()

