"""API v1 router aggregation. All routes use dependencies from dependencies.py."""

from fastapi import APIRouter

from app.api.v1.endpoints import auth, health, suppliers

api_router = APIRouter()

api_router.include_router(health.router, prefix="/health", tags=["health"])
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(suppliers.router, prefix="/suppliers", tags=["suppliers"])
