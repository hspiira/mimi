"""DB-backed session store. Uses same AsyncSession for transactional consistency."""

import secrets
from datetime import datetime, timedelta, timezone

from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.infrastructure.persistence.models.session import Session


class SessionStore:
    """Implements ISessionStore with database storage."""

    def __init__(self, session: AsyncSession, ttl_seconds: int = 86400) -> None:
        self._session = session
        self._ttl_seconds = ttl_seconds

    def _expires_at(self) -> datetime:
        return datetime.now(timezone.utc) + timedelta(seconds=self._ttl_seconds)

    async def create(self, user_id: str) -> str:
        """Create a session for user_id; return the session token."""
        token = secrets.token_urlsafe(32)
        if len(token) > 64:
            token = token[:64]
        s = Session(
            token=token,
            user_id=user_id,
            expires_at=self._expires_at(),
        )
        self._session.add(s)
        await self._session.flush()
        return token

    async def get(self, token: str) -> str | None:
        """Return user_id for valid token, or None if invalid/expired."""
        now = datetime.now(timezone.utc)
        result = await self._session.execute(
            select(Session.user_id).where(Session.token == token, Session.expires_at > now)
        )
        row = result.scalar_one_or_none()
        return row

    async def delete(self, token: str) -> None:
        """Delete the session (idempotent)."""
        await self._session.execute(delete(Session).where(Session.token == token))

    async def delete_all_for_user(self, user_id: str) -> None:
        """Delete all sessions for the given user."""
        await self._session.execute(delete(Session).where(Session.user_id == user_id))

    async def refresh_expiry(self, token: str) -> bool:
        """Extend session TTL (sliding expiry). Return True if token was valid."""
        now = datetime.now(timezone.utc)
        result = await self._session.execute(
            select(Session).where(Session.token == token, Session.expires_at > now)
        )
        s = result.scalar_one_or_none()
        if s is None:
            return False
        s.expires_at = self._expires_at()
        await self._session.flush()
        return True
