"""API v1 router aggregation. All routes use dependencies from dependencies.py."""

from fastapi import APIRouter

from app.api.v1.endpoints import (
    audit_log,
    auth,
    budgets,
    claims,
    delivery_notes,
    health,
    invoices,
    lpos,
    payments,
    purchase_requests,
    quotations,
    suppliers,
)

api_router = APIRouter()

api_router.include_router(health.router, prefix="/health", tags=["health"])
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(suppliers.router, prefix="/suppliers", tags=["suppliers"])
api_router.include_router(
    purchase_requests.router,
    prefix="/purchase-requests",
    tags=["purchase-requests"],
)
api_router.include_router(
    quotations.router,
    prefix="/quotations",
    tags=["quotations"],
)
api_router.include_router(lpos.router, prefix="/lpos", tags=["lpos"])
api_router.include_router(
    delivery_notes.router,
    prefix="/delivery-notes",
    tags=["delivery-notes"],
)
api_router.include_router(
    invoices.router,
    prefix="/invoices",
    tags=["invoices"],
)
api_router.include_router(
    payments.router,
    prefix="/payments",
    tags=["payments"],
)
api_router.include_router(
    budgets.router,
    prefix="/budgets",
    tags=["budgets"],
)
api_router.include_router(
    claims.router,
    prefix="/claims",
    tags=["claims"],
)
api_router.include_router(
    audit_log.router,
    prefix="/audit-log",
    tags=["audit-log"],
)
