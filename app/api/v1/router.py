"""API v1 router aggregation. All routes use dependencies from dependencies.py."""

from fastapi import APIRouter

from app.api.v1.endpoints import health

api_router = APIRouter()

api_router.include_router(health.router, prefix="/health", tags=["health"])
