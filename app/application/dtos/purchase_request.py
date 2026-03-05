"""DTOs for purchase request use cases."""

from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal

from app.domain.enums import PurchaseRequestStatus


@dataclass(frozen=True)
class PurchaseRequestResult:
    """Purchase request read-model."""

    id: str
    status: PurchaseRequestStatus
    requester_ref: str
    description: str
    created_at: datetime
    updated_at: datetime


@dataclass(frozen=True)
class PurchaseRequestCreate:
    """Input for creating a purchase request."""

    requester_ref: str
    description: str


# ----- PurchaseRequestLine -----


@dataclass(frozen=True)
class PurchaseRequestLineResult:
    id: str
    purchase_request_id: str
    line_number: int
    description: str
    quantity: Decimal
    unit_of_measure: str | None
    estimated_unit_price: Decimal | None
    estimated_total_amount: Decimal | None
    currency: str | None
    asset_category_id: str | None
    notes: str | None
    created_at: datetime
    updated_at: datetime


@dataclass(frozen=True)
class PurchaseRequestLineCreate:
    purchase_request_id: str
    line_number: int
    description: str
    quantity: Decimal
    unit_of_measure: str | None = None
    estimated_unit_price: Decimal | None = None
    estimated_total_amount: Decimal | None = None
    currency: str | None = None
    asset_category_id: str | None = None
    notes: str | None = None


@dataclass(frozen=True)
class PurchaseRequestLineUpdate:
    line_number: int | None = None
    description: str | None = None
    quantity: Decimal | None = None
    unit_of_measure: str | None = None
    estimated_unit_price: Decimal | None = None
    estimated_total_amount: Decimal | None = None
    currency: str | None = None
    asset_category_id: str | None = None
    notes: str | None = None


# ----- Approval -----


@dataclass(frozen=True)
class ApprovalResult:
    id: str
    approvable_type: str
    approvable_id: str
    approval_level: int
    status: str
    approver_user_id: str | None
    due_at: datetime | None
    decided_at: datetime | None
    decision_notes: str | None
    created_at: datetime
    updated_at: datetime


@dataclass(frozen=True)
class ApprovalCreate:
    approvable_type: str
    approvable_id: str
    approval_level: int
    status: str = "PENDING"
    approver_user_id: str | None = None
    due_at: datetime | None = None
    decision_notes: str | None = None
