"""Request/response schemas for invoice API."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict

from app.domain.enums import InvoiceStatus


class InvoiceCreate(BaseModel):
    """Request body for creating an invoice."""

    lpo_id: str
    amount_minor: int
    currency: str


class InvoiceResponse(BaseModel):
    """Response body for an invoice."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    lpo_id: str
    amount_minor: int
    currency: str
    status: InvoiceStatus
    created_at: datetime
    updated_at: datetime
