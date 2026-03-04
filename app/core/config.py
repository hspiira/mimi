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

    # Auth — session cookie
    session_cookie_name: str = "mimi_session"
    session_ttl_seconds: int = 86400  # 24 hours
    session_cookie_secure: bool = False  # True in production (HTTPS)
    session_cookie_samesite: str = "lax"
    session_sliding_expiry: bool = False

    # Auth — lockout
    max_failed_logins: int = 5
    lockout_minutes: int = 15

    # Frontend URL (for redirects after SSO, etc.)
    frontend_url: str = "http://localhost:3000"

    # Azure AD / Entra ID SSO (optional)
    azure_enabled: bool = False
    azure_tenant_id: str = ""
    azure_client_id: str = ""
    azure_client_secret: str = ""
    azure_redirect_uri: str = ""


@lru_cache
def get_settings() -> Settings:
    """Return cached application settings."""
    return Settings()
