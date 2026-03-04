"""Domain enums and status transition rules.

Single source of truth for all status values and allowed state transitions.
Use can_transition() / get_valid_transitions() in the application layer to
enforce invariants; raise TransitionViolationException when invalid.
"""

from enum import Enum
from typing import TypeVar

# ---------------------------------------------------------------------------
# Asset (Enterprise IT Asset Governance)
# ---------------------------------------------------------------------------


class AssetStatus(str, Enum):
    """Asset lifecycle status. See ENTERPRISE_ASSET_GOVERNANCE_DATA_MODEL.md."""

    DRAFT = "draft"
    PENDING_RECEIPT = "pending_receipt"
    RECEIVED = "received"
    IN_STOCK = "in_stock"
    ALLOCATED = "allocated"
    IN_USE = "in_use"
    IN_TRANSIT = "in_transit"
    IN_REPAIR = "in_repair"
    UNDER_MAINTENANCE = "under_maintenance"
    RETIRED = "retired"
    DISPOSED = "disposed"
    LOST = "lost"
    STOLEN = "stolen"
    WRITTEN_OFF = "written_off"
    INSURANCE_TOTAL_LOSS = "insurance_total_loss"
    CANNIBALIZED = "cannibalized"


class AssetCondition(str, Enum):
    """Physical/functional condition of an asset."""

    NEW = "new"
    GOOD = "good"
    FAIR = "fair"
    POOR = "poor"
    DAMAGED = "damaged"
    UNREPAIRABLE = "unrepairable"
    UNKNOWN = "unknown"


class AssetType(str, Enum):
    """High-level asset type for category classification."""

    HARDWARE = "hardware"
    SOFTWARE = "software"
    NETWORK = "network"
    PERIPHERAL = "peripheral"
    LICENSE = "license"
    OTHER = "other"


class CustodyType(str, Enum):
    """Type of assignment: ownership, custody, accountability."""

    OWNERSHIP = "ownership"
    CUSTODY = "custody"
    ACCOUNTABILITY = "accountability"
    SUPERVISOR = "supervisor"


class DisposalMethod(str, Enum):
    """How the asset was disposed."""

    SALE = "sale"
    DONATION = "donation"
    RECYCLING = "recycling"
    SCRAP = "scrap"
    TRADE_IN = "trade_in"
    DESTRUCTION = "destruction"
    LOST = "lost"
    STOLEN = "stolen"
    WRITE_OFF = "write_off"
    CANNIBALIZED = "cannibalized"
    OTHER = "other"


# ---------------------------------------------------------------------------
# Supplier
# ---------------------------------------------------------------------------


class SupplierStatus(str, Enum):
    """Supplier master data status.

    ACTIVE: can be used in quotations and LPOs.
    SUSPENDED: retained for history but should not be used for new business.
    """

    ACTIVE = "active"
    SUSPENDED = "suspended"


SUPPLIER_STATUS_TRANSITIONS: dict[SupplierStatus, set[SupplierStatus]] = {
    SupplierStatus.ACTIVE: {SupplierStatus.SUSPENDED},
    SupplierStatus.SUSPENDED: {SupplierStatus.ACTIVE},
}


# ---------------------------------------------------------------------------
# Quotation
# ---------------------------------------------------------------------------


class QuotationStatus(str, Enum):
    """Quotation status for a purchase request.

    Lifecycle: PENDING (received) → ACCEPTED or REJECTED.
    """

    PENDING = "pending"
    ACCEPTED = "accepted"
    REJECTED = "rejected"


QUOTATION_STATUS_TRANSITIONS: dict[QuotationStatus, set[QuotationStatus]] = {
    QuotationStatus.PENDING: {QuotationStatus.ACCEPTED, QuotationStatus.REJECTED},
    QuotationStatus.ACCEPTED: set(),
    QuotationStatus.REJECTED: set(),
}


# ---------------------------------------------------------------------------
# Purchase Request
# ---------------------------------------------------------------------------


class PurchaseRequestStatus(str, Enum):
    """Purchase request lifecycle status.

    Canonical flow:
      DRAFT → SUBMITTED → QUOTATIONS_RECEIVED → APPROVED → LPO_ISSUED → CLOSED
    Transitions must be validated in the application layer.
    """

    DRAFT = "draft"
    SUBMITTED = "submitted"
    QUOTATIONS_RECEIVED = "quotations_received"
    APPROVED = "approved"
    LPO_ISSUED = "lpo_issued"
    CLOSED = "closed"


# Allowed status transitions: from_status -> set of valid to_status
PURCHASE_REQUEST_TRANSITIONS: dict[
    PurchaseRequestStatus, set[PurchaseRequestStatus]
] = {
    PurchaseRequestStatus.DRAFT: {PurchaseRequestStatus.SUBMITTED},
    PurchaseRequestStatus.SUBMITTED: {
        PurchaseRequestStatus.QUOTATIONS_RECEIVED,
        PurchaseRequestStatus.DRAFT,
    },
    PurchaseRequestStatus.QUOTATIONS_RECEIVED: {
        PurchaseRequestStatus.APPROVED,
        PurchaseRequestStatus.SUBMITTED,
    },
    PurchaseRequestStatus.APPROVED: {
        PurchaseRequestStatus.LPO_ISSUED,
        PurchaseRequestStatus.QUOTATIONS_RECEIVED,
    },
    PurchaseRequestStatus.LPO_ISSUED: {PurchaseRequestStatus.CLOSED},
    PurchaseRequestStatus.CLOSED: set(),
}


# ---------------------------------------------------------------------------
# LPO
# ---------------------------------------------------------------------------


class LpoStatus(str, Enum):
    """LPO lifecycle status.

    Flow: ISSUED → PARTIALLY_DELIVERED (optional) → FULLY_DELIVERED → CLOSED.
    """

    ISSUED = "issued"
    PARTIALLY_DELIVERED = "partially_delivered"
    FULLY_DELIVERED = "fully_delivered"
    CLOSED = "closed"


LPO_STATUS_TRANSITIONS: dict[LpoStatus, set[LpoStatus]] = {
    LpoStatus.ISSUED: {
        LpoStatus.PARTIALLY_DELIVERED,
        LpoStatus.FULLY_DELIVERED,
    },
    LpoStatus.PARTIALLY_DELIVERED: {
        LpoStatus.PARTIALLY_DELIVERED,  # further partial deliveries
        LpoStatus.FULLY_DELIVERED,
        LpoStatus.CLOSED,
    },
    LpoStatus.FULLY_DELIVERED: {LpoStatus.CLOSED},
    LpoStatus.CLOSED: set(),
}


# ---------------------------------------------------------------------------
# Delivery Note
# ---------------------------------------------------------------------------


class DeliveryNoteStatus(str, Enum):
    """Delivery note status.

    Single recording state; partial vs full is reflected by quantities, not status.
    """

    RECORDED = "recorded"


# ---------------------------------------------------------------------------
# Invoice
# ---------------------------------------------------------------------------


class InvoiceStatus(str, Enum):
    """Invoice status.

    RECORDED: invoice created (partial invoicing allowed).
    PAID: fully paid (or treated as such for reporting).
    """

    RECORDED = "recorded"
    PAID = "paid"


INVOICE_STATUS_TRANSITIONS: dict[InvoiceStatus, set[InvoiceStatus]] = {
    InvoiceStatus.RECORDED: {InvoiceStatus.RECORDED, InvoiceStatus.PAID},
    InvoiceStatus.PAID: set(),
}


# ---------------------------------------------------------------------------
# Payment
# ---------------------------------------------------------------------------


class PaymentStatus(str, Enum):
    """Payment status.

    Single state: RECORDED. Partial payments are separate Payment records.
    """

    RECORDED = "recorded"


# ---------------------------------------------------------------------------
# Budget
# ---------------------------------------------------------------------------


class BudgetStatus(str, Enum):
    """Budget pool status."""

    ACTIVE = "active"
    CLOSED = "closed"


BUDGET_STATUS_TRANSITIONS: dict[BudgetStatus, set[BudgetStatus]] = {
    BudgetStatus.ACTIVE: {BudgetStatus.CLOSED},
    BudgetStatus.CLOSED: set(),
}


# ---------------------------------------------------------------------------
# Claim
# ---------------------------------------------------------------------------


class ClaimStatus(str, Enum):
    """Claim status (e.g. insurance-related)."""

    OPEN = "open"
    CLOSED = "closed"


CLAIM_STATUS_TRANSITIONS: dict[ClaimStatus, set[ClaimStatus]] = {
    ClaimStatus.OPEN: {ClaimStatus.CLOSED},
    ClaimStatus.CLOSED: set(),
}


# ---------------------------------------------------------------------------
# Repair (Enterprise Asset Governance)
# ---------------------------------------------------------------------------


class RepairStatus(str, Enum):
    """Repair order lifecycle. See ENTERPRISE_ASSET_GOVERNANCE_DATA_MODEL.md."""

    DRAFT = "draft"
    REQUESTED = "requested"
    APPROVED = "approved"
    IN_PROGRESS = "in_progress"
    AWAITING_PARTS = "awaiting_parts"
    AWAITING_VENDOR = "awaiting_vendor"
    COMPLETED = "completed"
    DEFERRED = "deferred"
    FAILED = "failed"


class FaultReportStatus(str, Enum):
    """Fault report lifecycle."""

    DRAFT = "draft"
    LOGGED = "logged"
    IN_REPAIR = "in_repair"
    RESOLVED = "resolved"
    CLOSED = "closed"
    CANCELLED = "cancelled"


class FaultType(str, Enum):
    """Type of fault."""

    HARDWARE = "hardware"
    SOFTWARE = "software"
    USER_ERROR = "user_error"
    ENVIRONMENT = "environment"
    OTHER = "other"


class Severity(str, Enum):
    """Fault/incident severity."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class RepairType(str, Enum):
    """Type of repair."""

    INTERNAL = "internal"
    VENDOR = "vendor"
    WARRANTY = "warranty"


class SparePartMovementType(str, Enum):
    """Spare part movement type."""

    IN = "in"
    OUT = "out"
    TRANSFER = "transfer"
    ADJUSTMENT = "adjustment"


# ---------------------------------------------------------------------------
# Insurance (Enterprise Asset Governance)
# ---------------------------------------------------------------------------


class InsuranceClaimStatus(str, Enum):
    """Insurance claim lifecycle. Doc ClaimStatus."""

    DRAFT = "draft"
    SUBMITTED = "submitted"
    UNDER_REVIEW = "under_review"
    APPROVED = "approved"
    PARTIALLY_PAID = "partially_paid"
    PAID = "paid"
    REJECTED = "rejected"
    WITHDRAWN = "withdrawn"
    CLOSED = "closed"


# ---------------------------------------------------------------------------
# Procurement (Enterprise Asset Governance)
# ---------------------------------------------------------------------------


class ProcurementStatus(str, Enum):
    """Procurement lifecycle (PR, PO, receipt, invoice, payment)."""

    DRAFT = "draft"
    PENDING_APPROVAL = "pending_approval"
    APPROVED = "approved"
    REJECTED = "rejected"
    SENT_TO_VENDOR = "sent_to_vendor"
    ACKNOWLEDGED = "acknowledged"
    PARTIALLY_RECEIVED = "partially_received"
    RECEIVED = "received"
    INVOICED = "invoiced"
    PARTIALLY_PAID = "partially_paid"
    PAID = "paid"
    CLOSED = "closed"
    CANCELLED = "cancelled"


class ApprovalStatus(str, Enum):
    """Approval step status."""

    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"
    DELEGATED = "delegated"
    EXPIRED = "expired"
    WITHDRAWN = "withdrawn"


# ---------------------------------------------------------------------------
# Warranty & SLA
# ---------------------------------------------------------------------------


class WarrantyStatus(str, Enum):
    """Warranty status."""

    ACTIVE = "active"
    EXPIRED = "expired"
    VOIDED = "voided"
    CLAIMED = "claimed"
    NOT_APPLICABLE = "not_applicable"


class SLAStatus(str, Enum):
    """SLA instance status."""

    PENDING = "pending"
    MET = "met"
    BREACHED = "breached"
    WARNING = "warning"
    PAUSED = "paused"
    CANCELLED = "cancelled"


# ---------------------------------------------------------------------------
# Asset valuation & depreciation
# ---------------------------------------------------------------------------


class ValuationType(str, Enum):
    """Asset valuation type (AssetValuationHistory)."""

    BOOK = "book"
    FAIR_VALUE = "fair_value"
    IMPAIRMENT = "impairment"


class DepreciationMethod(str, Enum):
    """Depreciation method."""

    STRAIGHT_LINE = "straight_line"
    DECLINING_BALANCE = "declining_balance"


class VendorType(str, Enum):
    """Vendor type (doc 1.4)."""

    SUPPLIER = "supplier"
    REPAIR = "repair"
    MAINTENANCE = "maintenance"
    INSURER = "insurer"
    OTHER = "other"


# ---------------------------------------------------------------------------
# Transition helpers (generic)
# ---------------------------------------------------------------------------

StatusT = TypeVar("StatusT", bound=Enum)


def can_transition(
    from_status: StatusT,
    to_status: StatusT,
    transitions: dict[StatusT, set[StatusT]],
) -> bool:
    """Return True if transition from_status -> to_status is allowed."""
    allowed = transitions.get(from_status, set())
    return to_status in allowed


def get_valid_transitions(
    status: StatusT,
    transitions: dict[StatusT, set[StatusT]],
) -> set[StatusT]:
    """Return the set of statuses that are valid targets from the given status."""
    return set(transitions.get(status, set()))


def is_terminal(status: StatusT, transitions: dict[StatusT, set[StatusT]]) -> bool:
    """Return True if no further transitions are allowed from this status."""
    return len(transitions.get(status, set())) == 0


__all__ = [
    "AssetStatus",
    "AssetCondition",
    "AssetType",
    "CustodyType",
    "DisposalMethod",
    "SupplierStatus",
    "SUPPLIER_STATUS_TRANSITIONS",
    "QuotationStatus",
    "QUOTATION_STATUS_TRANSITIONS",
    "PurchaseRequestStatus",
    "PURCHASE_REQUEST_TRANSITIONS",
    "LpoStatus",
    "LPO_STATUS_TRANSITIONS",
    "DeliveryNoteStatus",
    "InvoiceStatus",
    "INVOICE_STATUS_TRANSITIONS",
    "PaymentStatus",
    "BudgetStatus",
    "BUDGET_STATUS_TRANSITIONS",
    "ClaimStatus",
    "CLAIM_STATUS_TRANSITIONS",
    "RepairStatus",
    "FaultReportStatus",
    "FaultType",
    "Severity",
    "RepairType",
    "SparePartMovementType",
    "InsuranceClaimStatus",
    "ProcurementStatus",
    "ApprovalStatus",
    "WarrantyStatus",
    "SLAStatus",
    "ValuationType",
    "DepreciationMethod",
    "VendorType",
    "can_transition",
    "get_valid_transitions",
    "is_terminal",
]
