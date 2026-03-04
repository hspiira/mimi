"""Application DTOs."""

from app.application.dtos.asset import (
    AssetAssignmentHistoryResult,
    AssetCreate,
    AssetDepreciationScheduleCreate,
    AssetDepreciationScheduleResult,
    AssetResult,
    AssetStatusHistoryResult,
    AssetUpdate,
    AssetValuationHistoryCreate,
    AssetValuationHistoryResult,
)
from app.application.dtos.asset_category import (
    AssetCategoryCreate,
    AssetCategoryResult,
    AssetCategoryUpdate,
)
from app.application.dtos.audit_log import AuditLogEntry
from app.application.dtos.branch import BranchCreate, BranchResult, BranchUpdate
from app.application.dtos.budget import (
    BudgetCreate,
    BudgetReservationCreate,
    BudgetReservationResult,
    BudgetResult,
)
from app.application.dtos.claim import ClaimCreate, ClaimResult
from app.application.dtos.cost_center import (
    CostCenterCreate,
    CostCenterResult,
    CostCenterUpdate,
)
from app.application.dtos.currency import CurrencyResult
from app.application.dtos.tag_scheme import (
    TagSchemeCreate,
    TagSchemeResult,
    TagSchemeUpdate,
)
from app.application.dtos.delivery_note import DeliveryNoteCreate, DeliveryNoteResult
from app.application.dtos.invoice import InvoiceCreate, InvoiceResult
from app.application.dtos.lpo import IssueLpoInput, LpoResult
from app.application.dtos.payment import PaymentCreate, PaymentResult
from app.application.dtos.purchase_request import (
    PurchaseRequestCreate,
    PurchaseRequestResult,
)
from app.application.dtos.quotation import QuotationCreate, QuotationResult
from app.application.dtos.supplier import (
    SupplierCreate,
    SupplierResult,
    SupplierUpdate,
)
from app.application.dtos.user import UserResult
from app.application.dtos.vendor import (
    VendorCreate,
    VendorResult,
    VendorUpdate,
)

__all__ = [
    "AssetAssignmentHistoryResult",
    "AssetCreate",
    "AssetDepreciationScheduleCreate",
    "AssetDepreciationScheduleResult",
    "AssetResult",
    "AssetStatusHistoryResult",
    "AssetUpdate",
    "AssetValuationHistoryCreate",
    "AssetValuationHistoryResult",
    "AssetStatusHistoryResult",
    "AssetUpdate",
    "AssetCategoryCreate",
    "AssetCategoryResult",
    "AssetCategoryUpdate",
    "AuditLogEntry",
    "BranchCreate",
    "BranchResult",
    "BranchUpdate",
    "BudgetCreate",
    "BudgetReservationCreate",
    "BudgetReservationResult",
    "BudgetResult",
    "ClaimCreate",
    "ClaimResult",
    "CostCenterCreate",
    "CostCenterResult",
    "CostCenterUpdate",
    "CurrencyResult",
    "DeliveryNoteCreate",
    "DeliveryNoteResult",
    "InvoiceCreate",
    "InvoiceResult",
    "IssueLpoInput",
    "LpoResult",
    "PaymentCreate",
    "PaymentResult",
    "PurchaseRequestCreate",
    "PurchaseRequestResult",
    "QuotationCreate",
    "QuotationResult",
    "SupplierCreate",
    "SupplierResult",
    "SupplierUpdate",
    "TagSchemeCreate",
    "TagSchemeResult",
    "TagSchemeUpdate",
    "UserResult",
    "VendorCreate",
    "VendorResult",
    "VendorUpdate",
]
