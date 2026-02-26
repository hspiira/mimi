"""Request/response schemas for quotation API."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict

from app.domain.enums import QuotationStatus


class QuotationCreate(BaseModel):
    """Request body for creating a quotation."""

    purchase_request_id: str
    supplier_id: str
    amount_minor: int
    currency: str


class QuotationUpdateStatus(BaseModel):
    """Request body for updating quotation status (accept/reject)."""

    status: QuotationStatus


class QuotationResponse(BaseModel):
    """Response body for a quotation."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    purchase_request_id: str
    supplier_id: str
    amount_minor: int
    currency: str
    status: QuotationStatus
    created_at: datetime
    updated_at: datetime
