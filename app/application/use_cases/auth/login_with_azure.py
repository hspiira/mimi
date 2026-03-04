"""Login with Azure AD SSO use case."""

from app.application.dtos.user import UserResult
from app.application.interfaces.repositories import IAuditLogRepository, IUserRepository
from app.application.interfaces.session_store import ISessionStore

# Protocol for Azure client (avoid circular import)
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.application.interfaces.azure_oauth import IAzureOAuthClient


class LoginWithAzureUseCase:
    """Authenticates via Azure AD; find-or-create user, create session, audit."""

    def __init__(
        self,
        azure_client: "IAzureOAuthClient",
        user_repo: IUserRepository,
        session_store: ISessionStore,
        audit_repo: IAuditLogRepository,
    ) -> None:
        self._azure_client = azure_client
        self._user_repo = user_repo
        self._session_store = session_store
        self._audit_repo = audit_repo

    async def execute(self, code: str, state: str) -> tuple[str, UserResult]:
        """Validate state, exchange code, find-or-create user, create session. Returns (token, user)."""
        if not self._azure_client.validate_state(state):
            await self._audit_repo.append(
                entity_type="auth",
                entity_id="anonymous",
                action="SSO_FAILURE",
                actor="anonymous",
                details={"method": "azure", "reason": "invalid_state"},
            )
            raise ValueError("Invalid or expired state")

        try:
            azure_user = await self._azure_client.exchange_code_for_id_token(code)
        except Exception:
            await self._audit_repo.append(
                entity_type="auth",
                entity_id="anonymous",
                action="SSO_FAILURE",
                actor="anonymous",
                details={"method": "azure", "reason": "token_exchange"},
            )
            raise

        user = await self._user_repo.find_or_create_for_azure(
            azure_oid=azure_user.oid,
            email=azure_user.email or f"{azure_user.oid}@azure",
        )
        token = await self._session_store.create(user.id)
        await self._audit_repo.append(
            entity_type="auth",
            entity_id=user.id,
            action="SSO_SUCCESS",
            actor=user.id,
            details={"method": "azure"},
        )
        return token, user
