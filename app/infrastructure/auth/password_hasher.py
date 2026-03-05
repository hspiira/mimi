"""Argon2 password hasher. Constant-time verification."""

from argon2 import PasswordHasher as Argon2Hasher
from argon2.exceptions import VerifyMismatchError


class PasswordHasher:
    """Implements IPasswordHasher using Argon2."""

    def __init__(self) -> None:
        self._hasher = Argon2Hasher()

    def hash(self, plain: str) -> str:
        """Return a secure Argon2 hash of the plain password."""
        return self._hasher.hash(plain)

    def verify(self, plain: str, hashed: str) -> bool:
        """Return True if plain matches hashed; uses constant-time comparison."""
        try:
            self._hasher.verify(hashed, plain)
            return True
        except VerifyMismatchError:
            return False
