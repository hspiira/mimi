"""Logout from all sessions (revoke all sessions for the user)."""

from app.application.interfaces.repositories import IAuditLogRepository
from app.application.interfaces.session_store import ISessionStore


class LogoutAllUseCase:
    """Deletes all sessions for the user and audits."""

    def __init__(self, session_store: ISessionStore, audit_repo: IAuditLogRepository) -> None:
        self._session_store = session_store
        self._audit_repo = audit_repo

    async def execute(self, user_id: str) -> None:
        """Revoke all sessions for user_id and audit."""
        await self._session_store.delete_all_for_user(user_id)
        await self._audit_repo.append(
            entity_type="auth",
            entity_id=user_id,
            action="LOGOUT_ALL",
            actor=user_id,
            details=None,
        )
