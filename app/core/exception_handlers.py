"""Centralized exception handlers for the Mimi FastAPI app."""

import logging
from typing import Any

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.domain.exceptions import MimiException

logger = logging.getLogger(__name__)

_ERROR_CODE_STATUS: dict[str, int] = {
    "RESOURCE_NOT_FOUND": 404,
    "VALIDATION_ERROR": 400,
    "SERVICE_UNAVAILABLE": 503,
    "TRANSITION_VIOLATION": 409,
    "INVALID_CREDENTIALS": 401,
    "ACCOUNT_LOCKED": 403,
    "AUTHENTICATION_REQUIRED": 401,
    "FORBIDDEN": 403,
}


def _mimi_exception_handler(
    request: Request, exc: MimiException
) -> JSONResponse:
    status = _ERROR_CODE_STATUS.get(exc.error_code, 400)
    content = {
        "error": exc.error_code,
        "message": exc.message,
        "details": exc.details,
    }
    return JSONResponse(status_code=status, content=content)


def _make_errors_json_safe(obj: Any) -> Any:
    if isinstance(obj, Exception):
        return str(obj)
    if isinstance(obj, dict):
        return {k: _make_errors_json_safe(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_make_errors_json_safe(v) for v in obj]
    return obj


def _validation_exception_handler(
    request: Request, exc: RequestValidationError
) -> JSONResponse:
    details = _make_errors_json_safe(exc.errors())
    return JSONResponse(
        status_code=422,
        content={
            "error": "VALIDATION_ERROR",
            "message": "Request validation failed",
            "details": details,
        },
    )


def _http_exception_handler(
    request: Request, exc: StarletteHTTPException
) -> JSONResponse:
    return JSONResponse(
        status_code=exc.status_code,
        content={"error": "HTTP_ERROR", "message": exc.detail},
    )


def register_exception_handlers(app: FastAPI) -> None:
    """Register all exception handlers on the FastAPI app."""
    app.add_exception_handler(MimiException, _mimi_exception_handler)
    app.add_exception_handler(RequestValidationError, _validation_exception_handler)
    app.add_exception_handler(StarletteHTTPException, _http_exception_handler)

