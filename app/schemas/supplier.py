"""Request/response schemas for supplier API."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.domain.enums import SupplierStatus


class SupplierCreate(BaseModel):
    """Request body for creating a supplier. Name required; others optional."""

    name: str = Field(..., min_length=1, max_length=255)
    code: str | None = Field(None, max_length=64)
    contact_email: str | None = Field(None, max_length=255)
    contact_phone: str | None = Field(None, max_length=64)
    address: str | None = None
    tax_id: str | None = Field(None, max_length=64)
    default_currency: str | None = Field(None, min_length=3, max_length=3)
    notes: str | None = None


class SupplierUpdate(BaseModel):
    """Request body for partial update. Only provided fields are updated."""

    name: str | None = Field(None, min_length=1, max_length=255)
    status: SupplierStatus | None = None
    code: str | None = Field(None, max_length=64)
    contact_email: str | None = Field(None, max_length=255)
    contact_phone: str | None = Field(None, max_length=64)
    address: str | None = None
    tax_id: str | None = Field(None, max_length=64)
    default_currency: str | None = Field(None, min_length=3, max_length=3)
    notes: str | None = None


class SupplierResponse(BaseModel):
    """Response body for a supplier."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    name: str
    status: SupplierStatus
    code: str | None
    contact_email: str | None
    contact_phone: str | None
    address: str | None
    tax_id: str | None
    default_currency: str | None
    notes: str | None
    created_at: datetime
    updated_at: datetime
