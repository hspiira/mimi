"""Composition root: all FastAPI Depends for DB, repos, and use cases.

Routes must use only Depends(get_*) from this module. No manual
instantiation of repositories or services in endpoint modules.
"""

from app.core.config import Settings, get_settings

__all__ = ["get_settings"]


def get_settings_dep() -> Settings:
    """Dependency that returns application settings."""
    return get_settings()
