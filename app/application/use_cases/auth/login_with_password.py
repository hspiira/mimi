"""Login with email and password use case."""

from app.application.dtos.user import UserResult
from app.application.interfaces.password_hasher import IPasswordHasher
from app.application.interfaces.repositories import IAuditLogRepository, IUserRepository
from app.application.interfaces.session_store import ISessionStore
from app.domain.exceptions import AccountLockedException, InvalidCredentialsException


class LoginWithPasswordUseCase:
    """Authenticates user with email and password; creates session and audits."""

    def __init__(
        self,
        user_repo: IUserRepository,
        password_hasher: IPasswordHasher,
        session_store: ISessionStore,
        audit_repo: IAuditLogRepository,
        max_failed_logins: int = 5,
        lockout_minutes: int = 15,
    ) -> None:
        self._user_repo = user_repo
        self._password_hasher = password_hasher
        self._session_store = session_store
        self._audit_repo = audit_repo
        self._max_failed_logins = max_failed_logins
        self._lockout_minutes = lockout_minutes

    async def execute(self, email: str, password: str) -> tuple[str, UserResult]:
        """Verify credentials, create session, audit. Returns (session_token, user)."""
        from datetime import datetime, timedelta, timezone

        if not password or not email or not email.strip():
            raise InvalidCredentialsException("Invalid email or password")

        user = await self._user_repo.get_by_email(email.strip().lower())
        if user is None or user.password_hash is None:
            await self._audit_repo.append(
                entity_type="auth",
                entity_id="anonymous",
                action="LOGIN_FAILURE",
                actor="anonymous",
                details={"method": "password", "reason": "unknown_or_no_password"},
            )
            raise InvalidCredentialsException("Invalid email or password")

        now = datetime.now(timezone.utc)
        if user.locked_until and user.locked_until > now:
            await self._audit_repo.append(
                entity_type="auth",
                entity_id=user.id,
                action="LOGIN_LOCKED",
                actor=user.id,
                details={"method": "password"},
            )
            raise AccountLockedException("Account temporarily locked")

        if not self._password_hasher.verify(password, user.password_hash):
            new_count = user.failed_login_count + 1
            await self._user_repo.increment_failed_login(user.id)
            locked_until = None
            if new_count >= self._max_failed_logins:
                locked_until = now + timedelta(minutes=self._lockout_minutes)
                await self._user_repo.set_locked_until(user.id, locked_until)
            await self._audit_repo.append(
                entity_type="auth",
                entity_id=user.id,
                action="LOGIN_FAILURE",
                actor=user.id,
                details={"method": "password", "reason": "invalid_password"},
            )
            raise InvalidCredentialsException("Invalid email or password")

        await self._user_repo.reset_failed_login(user.id)
        token = await self._session_store.create(user.id)
        await self._audit_repo.append(
            entity_type="auth",
            entity_id=user.id,
            action="LOGIN_SUCCESS",
            actor=user.id,
            details={"method": "password"},
        )
        return token, UserResult(id=user.id, email=user.email, roles=user.roles)
