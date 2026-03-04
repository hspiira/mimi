"""Auth use cases."""

from app.application.use_cases.auth.get_current_user import GetCurrentUserUseCase
from app.application.use_cases.auth.login_with_azure import LoginWithAzureUseCase
from app.application.use_cases.auth.login_with_password import LoginWithPasswordUseCase
from app.application.use_cases.auth.logout import LogoutUseCase
from app.application.use_cases.auth.logout_all import LogoutAllUseCase

__all__ = [
    "GetCurrentUserUseCase",
    "LoginWithAzureUseCase",
    "LoginWithPasswordUseCase",
    "LogoutAllUseCase",
    "LogoutUseCase",
]
