"""Logout use case: invalidate session and audit."""

from app.application.interfaces.repositories import IAuditLogRepository
from app.application.interfaces.session_store import ISessionStore


class LogoutUseCase:
    """Deletes session and records logout in audit log. Idempotent if token missing."""

    def __init__(self, session_store: ISessionStore, audit_repo: IAuditLogRepository) -> None:
        self._session_store = session_store
        self._audit_repo = audit_repo

    async def execute(self, session_token: str | None) -> None:
        """Invalidate session; audit with user_id if token was valid."""
        if not session_token or not session_token.strip():
            return
        token = session_token.strip()
        user_id = await self._session_store.get(token)
        await self._session_store.delete(token)
        if user_id:
            await self._audit_repo.append(
                entity_type="auth",
                entity_id=user_id,
                action="LOGOUT",
                actor=user_id,
                details=None,
            )
