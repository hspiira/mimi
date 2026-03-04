"""Session store interface (port). Server-side session storage."""

from typing import Protocol


class ISessionStore(Protocol):
    """Protocol for server-side session storage."""

    async def create(self, user_id: str) -> str:
        """Create a session for user_id; return the session token."""
        ...

    async def get(self, token: str) -> str | None:
        """Return user_id for valid token, or None if invalid/expired."""
        ...

    async def delete(self, token: str) -> None:
        """Delete the session (idempotent)."""
        ...

    async def delete_all_for_user(self, user_id: str) -> None:
        """Delete all sessions for the given user."""
        ...

    async def refresh_expiry(self, token: str) -> bool:
        """Extend session TTL (sliding expiry). Return True if token was valid."""
        ...
