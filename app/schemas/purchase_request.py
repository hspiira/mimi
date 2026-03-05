"""Request/response schemas for purchase request API."""

from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

from app.domain.enums import PurchaseRequestStatus


# ----- PurchaseRequestLine -----


class PurchaseRequestLineCreate(BaseModel):
    line_number: int = Field(..., ge=0)
    description: str = Field(..., max_length=500)
    quantity: Decimal = Field(..., gt=0)
    unit_of_measure: str | None = Field(None, max_length=32)
    estimated_unit_price: Decimal | None = None
    estimated_total_amount: Decimal | None = None
    currency: str | None = Field(None, max_length=3)
    asset_category_id: str | None = None
    notes: str | None = None


class PurchaseRequestLineUpdate(BaseModel):
    line_number: int | None = Field(None, ge=0)
    description: str | None = Field(None, max_length=500)
    quantity: Decimal | None = Field(None, gt=0)
    unit_of_measure: str | None = None
    estimated_unit_price: Decimal | None = None
    estimated_total_amount: Decimal | None = None
    currency: str | None = None
    asset_category_id: str | None = None
    notes: str | None = None


class PurchaseRequestLineResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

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


# ----- Approval -----


class ApprovalCreate(BaseModel):
    approval_level: int = Field(..., ge=0)
    status: str = Field("PENDING", max_length=32)
    approver_user_id: str | None = None
    due_at: datetime | None = None
    decision_notes: str | None = None


class ApprovalResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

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


# ----- PurchaseRequest -----


class PurchaseRequestCreate(BaseModel):
    """Request body for creating a purchase request."""

    requester_ref: str
    description: str = ""


class PurchaseRequestUpdateStatus(BaseModel):
    """Request body for updating status."""

    status: PurchaseRequestStatus


class PurchaseRequestResponse(BaseModel):
    """Response body for a purchase request."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    status: PurchaseRequestStatus
    requester_ref: str
    description: str
    created_at: datetime
    updated_at: datetime
