"""Auth endpoints (stub implementation for frontend journey).

Real auth will validate credentials and use proper session/token storage.
See docs/AUTH_API_CONTRACT.md for the contract the frontend expects.
"""

from fastapi import APIRouter, Request, Response
from fastapi.responses import JSONResponse
from pydantic import BaseModel

router = APIRouter()

SESSION_COOKIE_NAME = "mimi_session"
STUB_USER = {"id": "stub-user-id", "email": "user@example.com"}


class LoginBody(BaseModel):
    """Request body for POST /auth/login."""

    email: str
    password: str


@router.post("/login")
async def login(body: LoginBody, response: Response) -> dict:
    """Accept login and set session cookie (stub: accepts any email/password)."""
    # Stub: do not validate credentials; real impl will use application layer.
    response.set_cookie(
        key=SESSION_COOKIE_NAME,
        value="stub-session",
        httponly=True,
        samesite="lax",
        max_age=86400,
    )
    return {"user": STUB_USER}


@router.get("/me", response_model=None)
async def me(request: Request) -> dict | JSONResponse:
    """Return current user if session is valid (stub: any cookie value)."""
    if request.cookies.get(SESSION_COOKIE_NAME) is None:
        return JSONResponse(status_code=401, content={"detail": "Not authenticated"})
    return {"user": STUB_USER}


@router.post("/logout")
async def logout(response: Response) -> dict:
    """Clear session (stub: clear cookie)."""
    response.delete_cookie(SESSION_COOKIE_NAME)
    return {}
