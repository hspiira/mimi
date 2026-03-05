"""API v1 router aggregation. All routes use dependencies from dependencies.py."""

from fastapi import APIRouter

from app.api.v1.endpoints import (
    asset_categories,
    assets,
    audit_log,
    auth,
    branches,
    budgets,
    claims,
    compliance_checks,
    cost_centers,
    cost_tracking_breakdown,
    currencies,
    delivery_notes,
    fault_reports,
    health,
    insurance_claims,
    insurance_policies,
    invoices,
    lpos,
    payments,
    procurement_invoices,
    purchase_orders,
    purchase_requests,
    quotations,
    repair_orders,
    spare_parts,
    suppliers,
    tag_schemes,
    vendor_contracts,
    vendors,
    warranties,
)

api_router = APIRouter()

api_router.include_router(health.router, prefix="/health", tags=["health"])
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(suppliers.router, prefix="/suppliers", tags=["suppliers"])
api_router.include_router(branches.router, prefix="/branches", tags=["branches"])
api_router.include_router(
    cost_centers.router, prefix="/cost-centers", tags=["cost-centers"]
)
api_router.include_router(
    asset_categories.router,
    prefix="/asset-categories",
    tags=["asset-categories"],
)
api_router.include_router(
    currencies.router, prefix="/currencies", tags=["currencies"]
)
api_router.include_router(
    tag_schemes.router, prefix="/tag-schemes", tags=["tag-schemes"]
)
api_router.include_router(assets.router, prefix="/assets", tags=["assets"])
api_router.include_router(vendors.router, prefix="/vendors", tags=["vendors"])
api_router.include_router(
    spare_parts.router,
    prefix="/spare-parts",
    tags=["spare-parts"],
)
api_router.include_router(
    fault_reports.router,
    prefix="/fault-reports",
    tags=["fault-reports"],
)
api_router.include_router(
    repair_orders.router,
    prefix="/repair-orders",
    tags=["repair-orders"],
)
api_router.include_router(
    warranties.router,
    prefix="/warranties",
    tags=["warranties"],
)
api_router.include_router(
    insurance_policies.router,
    prefix="/insurance-policies",
    tags=["insurance-policies"],
)
api_router.include_router(
    insurance_claims.router,
    prefix="/insurance-claims",
    tags=["insurance-claims"],
)
api_router.include_router(
    compliance_checks.router,
    prefix="/compliance-checks",
    tags=["compliance-checks"],
)
api_router.include_router(
    vendor_contracts.router,
    prefix="/vendor-contracts",
    tags=["vendor-contracts"],
)
api_router.include_router(
    purchase_requests.router,
    prefix="/purchase-requests",
    tags=["purchase-requests"],
)
api_router.include_router(
    purchase_orders.router,
    prefix="/purchase-orders",
    tags=["purchase-orders"],
)
api_router.include_router(
    procurement_invoices.router,
    prefix="/procurement-invoices",
    tags=["procurement-invoices"],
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
    cost_tracking_breakdown.router,
    prefix="/cost-tracking-breakdown",
    tags=["cost-tracking-breakdown"],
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
