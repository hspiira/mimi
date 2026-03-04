"""Password hasher interface (port). Implementation must use constant-time comparison."""

from typing import Protocol


class IPasswordHasher(Protocol):
    """Protocol for password hashing and verification."""

    def hash(self, plain: str) -> str:
        """Return a secure hash of the plain password."""
        ...

    def verify(self, plain: str, hashed: str) -> bool:
        """Return True if plain matches hashed; must use constant-time comparison."""
        ...
