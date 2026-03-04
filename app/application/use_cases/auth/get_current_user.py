"""Get current user from session token use case."""

from app.application.dtos.user import UserResult
from app.application.interfaces.repositories import IUserRepository
from app.application.interfaces.session_store import ISessionStore


class GetCurrentUserUseCase:
    """Resolves session token to current user; optionally refreshes session expiry."""

    def __init__(
        self,
        session_store: ISessionStore,
        user_repo: IUserRepository,
        sliding_expiry: bool = False,
    ) -> None:
        self._session_store = session_store
        self._user_repo = user_repo
        self._sliding_expiry = sliding_expiry

    async def execute(self, session_token: str | None) -> UserResult | None:
        """Return UserResult if token is valid, else None."""
        if not session_token or not session_token.strip():
            return None
        token = session_token.strip()
        user_id = await self._session_store.get(token)
        if user_id is None:
            return None
        if self._sliding_expiry:
            await self._session_store.refresh_expiry(token)
        user = await self._user_repo.get_by_id(user_id)
        return user
