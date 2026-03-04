"""Create a user with email and password (for local/dev). Requires DATABASE_URL.

Usage: uv run python -m scripts.create_user <email> <password>
"""

import asyncio
import sys

from app.infrastructure.auth import PasswordHasher
from app.infrastructure.persistence.database import AsyncSessionLocal, _ensure_engine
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

    _ensure_engine()
    if AsyncSessionLocal is None:
        print("DATABASE_URL not configured.", file=sys.stderr)
        sys.exit(1)

    hasher = PasswordHasher()
    password_hash = hasher.hash(password)

    async with AsyncSessionLocal() as session:
        async with session.begin():
            from sqlalchemy import select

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


if __name__ == "__main__":
    asyncio.run(main())
