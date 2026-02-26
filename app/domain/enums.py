"""Domain enums. Single source of truth for status values."""

from enum import Enum


class QuotationStatus(str, Enum):
    """Quotation status for a purchase request."""

    PENDING = "pending"
    ACCEPTED = "accepted"
    REJECTED = "rejected"


class PurchaseRequestStatus(str, Enum):
    """Purchase request lifecycle status. Transitions must be validated."""

    DRAFT = "draft"
    SUBMITTED = "submitted"
    QUOTATIONS_RECEIVED = "quotations_received"
    APPROVED = "approved"
    LPO_ISSUED = "lpo_issued"
    CLOSED = "closed"


# Allowed status transitions: from_status -> set of valid to_status
PURCHASE_REQUEST_TRANSITIONS: dict[PurchaseRequestStatus, set[PurchaseRequestStatus]] = {
    PurchaseRequestStatus.DRAFT: {PurchaseRequestStatus.SUBMITTED},
    PurchaseRequestStatus.SUBMITTED: {PurchaseRequestStatus.QUOTATIONS_RECEIVED, PurchaseRequestStatus.DRAFT},
    PurchaseRequestStatus.QUOTATIONS_RECEIVED: {PurchaseRequestStatus.APPROVED, PurchaseRequestStatus.SUBMITTED},
    PurchaseRequestStatus.APPROVED: {PurchaseRequestStatus.LPO_ISSUED, PurchaseRequestStatus.QUOTATIONS_RECEIVED},
    PurchaseRequestStatus.LPO_ISSUED: {PurchaseRequestStatus.CLOSED},
    PurchaseRequestStatus.CLOSED: set(),
}


class LpoStatus(str, Enum):
    """LPO lifecycle status."""

    ISSUED = "issued"
    PARTIALLY_DELIVERED = "partially_delivered"
    FULLY_DELIVERED = "fully_delivered"
    CLOSED = "closed"


class DeliveryNoteStatus(str, Enum):
    """Delivery note status."""

    RECORDED = "recorded"


class InvoiceStatus(str, Enum):
    """Invoice status."""

    RECORDED = "recorded"
    PAID = "paid"


class PaymentStatus(str, Enum):
    """Payment status."""

    RECORDED = "recorded"


class BudgetStatus(str, Enum):
    """Budget pool status."""

    ACTIVE = "active"
    CLOSED = "closed"


class ClaimStatus(str, Enum):
    """Claim status (e.g. insurance-related)."""

    OPEN = "open"
    CLOSED = "closed"
