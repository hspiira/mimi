"""DTOs for user and auth use cases."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class UserResult:
    """User read-model returned to API/frontend (id, email, roles only)."""

    id: str
    email: str
    roles: list[str]


@dataclass
class UserLoginData:
    """Internal DTO for login use case: user with password hash and lockout fields."""

    id: str
    email: str
    password_hash: str | None
    failed_login_count: int
    locked_until: datetime | None
    roles: list[str]
