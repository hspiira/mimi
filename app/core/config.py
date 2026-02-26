"""Application configuration. Single source of truth; no direct os.environ in app/infra."""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Settings loaded from environment and .env."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "mimi"
    debug: bool = False

    # Database (required when persistence is used)
    database_url: str = ""

    # CORS
    allowed_origins: str = "http://localhost:3000,http://localhost:8080"


@lru_cache
def get_settings() -> Settings:
    """Return cached application settings."""
    return Settings()
