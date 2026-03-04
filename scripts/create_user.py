"""Create a user with email and password (for local/dev). Requires DATABASE_URL.

Usage: uv run python -m scripts.create_user <email> <password>

Set DATABASE_URL in .env or export it, e.g.:
  export DATABASE_URL=postgresql+asyncpg://USER@localhost:5432/mimi
"""

import asyncio
import os
import sys

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from app.infrastructure.auth import PasswordHasher
from app.infrastructure.persistence.models.user import User


async def main() -> None:
    if len(sys.argv) != 3:
        print("Usage: uv run python -m scripts.create_user <email> <password>", file=sys.stderr)
        sys.exit(1)
    email = sys.argv[1].strip().lower()
    password = sys.argv[2]
    if not email or not password:
        print("Email and password must be non-empty.", file=sys.stderr)
        sys.exit(1)

    database_url = os.environ.get("DATABASE_URL")
    if not database_url:
        from app.core.config import get_settings
        database_url = get_settings().database_url
    if not database_url:
        print("DATABASE_URL not configured. Set it in .env or export it.", file=sys.stderr)
        sys.exit(1)

    engine = create_async_engine(database_url, echo=False, pool_pre_ping=True)
    async_session_factory = async_sessionmaker(
        bind=engine,
        class_=AsyncSession,
        expire_on_commit=False,
        autoflush=False,
        autocommit=False,
    )

    hasher = PasswordHasher()
    password_hash = hasher.hash(password)

    async with async_session_factory() as session:
        async with session.begin():
            result = await session.execute(select(User).where(User.email == email))
            existing = result.scalar_one_or_none()
            if existing:
                print(f"User with email {email} already exists.", file=sys.stderr)
                sys.exit(1)
            user = User(
                email=email,
                password_hash=password_hash,
                roles=["Requester"],
            )
            session.add(user)
            await session.flush()
            print(f"Created user id={user.id} email={user.email}")

    await engine.dispose()


if __name__ == "__main__":
    asyncio.run(main())
