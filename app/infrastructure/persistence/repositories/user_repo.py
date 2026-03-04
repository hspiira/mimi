"""User repository implementation."""

from datetime import datetime

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.user import UserLoginData, UserResult
from app.infrastructure.persistence.models.user import User


def _to_result(u: User) -> UserResult:
    """Map ORM to UserResult."""
    roles = list(u.roles) if u.roles else []
    return UserResult(id=u.id, email=u.email, roles=roles)


def _to_login_data(u: User) -> UserLoginData:
    """Map ORM to UserLoginData (internal for password login)."""
    roles = list(u.roles) if u.roles else []
    return UserLoginData(
        id=u.id,
        email=u.email,
        password_hash=u.password_hash,
        failed_login_count=u.failed_login_count or 0,
        locked_until=u.locked_until,
        roles=roles,
    )


class UserRepository:
    """Implements IUserRepository."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, id: str) -> UserResult | None:
        """Return user by id or None."""
        result = await self._session.execute(select(User).where(User.id == id))
        row = result.scalar_one_or_none()
        return _to_result(row) if row else None

    async def get_by_email(self, email: str) -> UserLoginData | None:
        """Return user with login data by email or None."""
        result = await self._session.execute(select(User).where(User.email == email))
        row = result.scalar_one_or_none()
        return _to_login_data(row) if row else None

    async def get_by_azure_oid(self, azure_oid: str) -> UserResult | None:
        """Return user by Azure object id or None."""
        result = await self._session.execute(select(User).where(User.azure_oid == azure_oid))
        row = result.scalar_one_or_none()
        return _to_result(row) if row else None

    async def create(
        self,
        email: str,
        password_hash: str | None = None,
        azure_oid: str | None = None,
        roles: list[str] | None = None,
    ) -> UserResult:
        """Create a user. Either password_hash or azure_oid must be set."""
        roles_list = list(roles) if roles else ["Requester"]
        user = User(
            email=email,
            password_hash=password_hash,
            azure_oid=azure_oid,
            roles=roles_list,
        )
        self._session.add(user)
        await self._session.flush()
        return _to_result(user)

    async def find_or_create_for_azure(self, azure_oid: str, email: str) -> UserResult:
        """Find user by azure_oid or create with email and azure_oid. Same transaction."""
        existing = await self.get_by_azure_oid(azure_oid)
        if existing:
            return existing
        return await self.create(email=email, azure_oid=azure_oid, roles=["Requester"])

    async def update_password(self, user_id: str, password_hash: str) -> None:
        """Update user password hash."""
        result = await self._session.execute(select(User).where(User.id == user_id))
        user = result.scalar_one_or_none()
        if user:
            user.password_hash = password_hash
            await self._session.flush()

    async def increment_failed_login(self, user_id: str) -> None:
        """Increment failed login count."""
        result = await self._session.execute(select(User).where(User.id == user_id))
        user = result.scalar_one_or_none()
        if user:
            user.failed_login_count = (user.failed_login_count or 0) + 1
            await self._session.flush()

    async def reset_failed_login(self, user_id: str) -> None:
        """Reset failed login count and clear locked_until."""
        result = await self._session.execute(select(User).where(User.id == user_id))
        user = result.scalar_one_or_none()
        if user:
            user.failed_login_count = 0
            user.locked_until = None
            await self._session.flush()

    async def set_locked_until(self, user_id: str, locked_until: datetime | None) -> None:
        """Set account locked_until timestamp (None to unlock)."""
        result = await self._session.execute(select(User).where(User.id == user_id))
        user = result.scalar_one_or_none()
        if user:
            user.locked_until = locked_until
            await self._session.flush()
