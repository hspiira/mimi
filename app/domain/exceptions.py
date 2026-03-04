"""Domain exceptions for the Mimi application.

These represent business rule or configuration violations and are mapped
to HTTP responses by app.core.exception_handlers.
"""

from typing import Any


class MimiException(Exception):
    """Base exception for all Mimi application errors."""

    def __init__(
        self,
        message: str,
        error_code: str | None = None,
        details: dict[str, Any] | None = None,
    ) -> None:
        self.message = message
        self.error_code = error_code or self.__class__.__name__
        self.details = details or {}
        super().__init__(self.message)


class ValidationException(MimiException):
    """Raised when domain/application validation fails."""

    def __init__(self, message: str, field: str | None = None) -> None:
        details = {"field": field} if field else {}
        super().__init__(message, "VALIDATION_ERROR", details)


class ResourceNotFoundException(MimiException):
    """Raised when a requested resource is not found."""

    def __init__(self, resource_type: str, resource_id: str) -> None:
        details = {"resource_type": resource_type, "resource_id": resource_id}
        super().__init__(
            f"{resource_type} not found: {resource_id}",
            "RESOURCE_NOT_FOUND",
            details,
        )


class SqlNotConfiguredException(MimiException):
    """Raised when an operation requires SQL but the database is not configured."""

    def __init__(self) -> None:
        super().__init__(
            "This operation requires a SQL database that is not configured.",
            "SERVICE_UNAVAILABLE",
        )


class TransitionViolationException(MimiException):
    """Raised when a status transition is not allowed."""

    def __init__(self, message: str, from_status: str, to_status: str) -> None:
        super().__init__(
            message,
            "TRANSITION_VIOLATION",
            {"from_status": from_status, "to_status": to_status},
        )


class InvalidCredentialsException(MimiException):
    """Raised when login credentials are invalid (wrong password or unknown user)."""

    def __init__(self, message: str = "Invalid email or password") -> None:
        super().__init__(message, "INVALID_CREDENTIALS")


class AccountLockedException(MimiException):
    """Raised when the account is temporarily locked after too many failed logins."""

    def __init__(self, message: str = "Account temporarily locked") -> None:
        super().__init__(message, "ACCOUNT_LOCKED")


class AuthenticationRequiredException(MimiException):
    """Raised when an authenticated user is required but none is present."""

    def __init__(self, message: str = "Authentication required") -> None:
        super().__init__(message, "AUTHENTICATION_REQUIRED")


class ForbiddenException(MimiException):
    """Raised when the user is authenticated but not allowed to perform the action."""

    def __init__(self, message: str = "Forbidden") -> None:
        super().__init__(message, "FORBIDDEN")

