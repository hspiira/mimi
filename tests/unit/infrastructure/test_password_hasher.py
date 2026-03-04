"""Unit tests for PasswordHasher (Argon2)."""

import pytest

from app.infrastructure.auth.password_hasher import PasswordHasher


def test_hash_returns_non_empty_string() -> None:
    hasher = PasswordHasher()
    result = hasher.hash("secret")
    assert isinstance(result, str)
    assert len(result) > 0
    assert result != "secret"


def test_hash_different_each_time() -> None:
    hasher = PasswordHasher()
    a = hasher.hash("secret")
    b = hasher.hash("secret")
    assert a != b


def test_verify_accepts_correct_password() -> None:
    hasher = PasswordHasher()
    hashed = hasher.hash("secret")
    assert hasher.verify("secret", hashed) is True


def test_verify_rejects_wrong_password() -> None:
    hasher = PasswordHasher()
    hashed = hasher.hash("secret")
    assert hasher.verify("wrong", hashed) is False


def test_verify_rejects_empty_password() -> None:
    hasher = PasswordHasher()
    hashed = hasher.hash("secret")
    assert hasher.verify("", hashed) is False
