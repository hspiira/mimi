"""Request/response schemas for payment API."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict

from app.domain.enums import PaymentStatus


class PaymentCreate(BaseModel):
    """Request body for creating a payment."""

    invoice_id: str
    amount_minor: int
    currency: str


class PaymentResponse(BaseModel):
    """Response body for a payment."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    invoice_id: str
    amount_minor: int
    currency: str
    status: PaymentStatus
    paid_at: datetime | None
    created_at: datetime
    updated_at: datetime
