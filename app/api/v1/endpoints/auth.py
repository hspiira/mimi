"""Auth endpoints. Session cookie; password and Azure SSO."""

from typing import Annotated

from fastapi import APIRouter, Depends, Request, Response
from fastapi.responses import JSONResponse, RedirectResponse
from pydantic import BaseModel

from app.api.v1.dependencies import (
    get_azure_oauth_client,
    get_current_user_required,
    get_get_current_user_use_case,
    get_login_with_azure_use_case,
    get_login_with_password_use_case,
    get_logout_all_use_case,
    get_logout_use_case,
    get_settings_dep,
)
from app.application.dtos.user import UserResult
from app.application.use_cases.auth import (
    GetCurrentUserUseCase,
    LoginWithAzureUseCase,
    LoginWithPasswordUseCase,
    LogoutAllUseCase,
    LogoutUseCase,
)
from app.core.config import Settings
from app.domain.exceptions import AccountLockedException, InvalidCredentialsException
from app.infrastructure.auth.rate_limiter import check_login_rate_limit

router = APIRouter()


class LoginBody(BaseModel):
    """Request body for POST /auth/login."""

    email: str
    password: str


def _user_to_dict(user: UserResult) -> dict:
    """Serialize UserResult for JSON response."""
    return {"id": user.id, "email": user.email, "roles": user.roles}


def _set_session_cookie(response: Response, settings: Settings, token: str) -> None:
    """Set HttpOnly session cookie from settings."""
    response.set_cookie(
        key=settings.session_cookie_name,
        value=token,
        httponly=True,
        secure=settings.session_cookie_secure,
        samesite=settings.session_cookie_samesite,
        max_age=settings.session_ttl_seconds,
        path="/",
    )


def _clear_session_cookie(response: Response, settings: Settings) -> None:
    """Clear session cookie (same name and path as set)."""
    response.delete_cookie(
        key=settings.session_cookie_name,
        path="/",
    )


@router.post("/login")
async def login(
    request: Request,
    body: LoginBody,
    response: Response,
    settings: Annotated[Settings, Depends(get_settings_dep)],
    use_case: Annotated[LoginWithPasswordUseCase, Depends(get_login_with_password_use_case)],
) -> dict:
    """Authenticate with email and password; set session cookie on success."""
    try:
        check_login_rate_limit(request.client.host if request.client else "unknown")
    except RuntimeError:
        return JSONResponse(
            status_code=429,
            content={"detail": "Too many login attempts. Try again later."},
        )
    try:
        token, user = await use_case.execute(email=body.email, password=body.password)
    except InvalidCredentialsException:
        return JSONResponse(
            status_code=401,
            content={"detail": "Invalid email or password"},
        )
    except AccountLockedException:
        return JSONResponse(
            status_code=403,
            content={"detail": "Account temporarily locked"},
        )
    _set_session_cookie(response, settings, token)
    return {"user": _user_to_dict(user)}


@router.get("/me", response_model=None)
async def me(
    request: Request,
    settings: Annotated[Settings, Depends(get_settings_dep)],
    use_case: Annotated[GetCurrentUserUseCase, Depends(get_get_current_user_use_case)],
) -> dict | JSONResponse:
    """Return current user if session is valid."""
    token = request.cookies.get(settings.session_cookie_name)
    user = await use_case.execute(token)
    if user is None:
        return JSONResponse(status_code=401, content={"detail": "Not authenticated"})
    return {"user": _user_to_dict(user)}


@router.post("/logout-all")
async def logout_all(
    request: Request,
    response: Response,
    settings: Annotated[Settings, Depends(get_settings_dep)],
    current_user: Annotated[UserResult, Depends(get_current_user_required)],
    use_case: Annotated[LogoutAllUseCase, Depends(get_logout_all_use_case)],
) -> dict:
    """Revoke all sessions for the current user; clear cookie."""
    token = request.cookies.get(settings.session_cookie_name)
    await use_case.execute(current_user.id)
    _clear_session_cookie(response, settings)
    return {}


@router.post("/logout")
async def logout(
    request: Request,
    response: Response,
    settings: Annotated[Settings, Depends(get_settings_dep)],
    use_case: Annotated[LogoutUseCase, Depends(get_logout_use_case)],
) -> dict:
    """Clear session and cookie."""
    token = request.cookies.get(settings.session_cookie_name)
    await use_case.execute(token)
    _clear_session_cookie(response, settings)
    return {}


@router.get("/azure/login")
async def azure_login(
    settings: Annotated[Settings, Depends(get_settings_dep)],
    azure_client: Annotated["AzureOAuthClient | None", Depends(get_azure_oauth_client)],
) -> RedirectResponse:
    """Redirect to Azure AD authorize URL with state."""
    if not settings.azure_enabled or not azure_client:
        return RedirectResponse(url=f"{settings.frontend_url}/login?error=sso_disabled", status_code=302)
    state = azure_client.create_state()
    url = azure_client.get_authorize_url(state)
    return RedirectResponse(url=url, status_code=302)


@router.get("/azure/callback")
async def azure_callback(
    response: Response,
    settings: Annotated[Settings, Depends(get_settings_dep)],
    use_case: Annotated[
        "LoginWithAzureUseCase | None",
        Depends(get_login_with_azure_use_case),
    ],
    code: str | None = None,
    state: str | None = None,
    error: str | None = None,
) -> RedirectResponse:
    """Handle Azure redirect; exchange code, create session, redirect to frontend."""
    login_url = f"{settings.frontend_url}/login"
    if error or not code or not state:
        return RedirectResponse(url=f"{login_url}?error=sso_failed", status_code=302)
    if use_case is None:
        return RedirectResponse(url=f"{login_url}?error=sso_disabled", status_code=302)
    try:
        token, user = await use_case.execute(code=code, state=state)
    except Exception:
        return RedirectResponse(url=f"{login_url}?error=sso_failed", status_code=302)
    _set_session_cookie(response, settings, token)
    return RedirectResponse(url=settings.frontend_url, status_code=302)