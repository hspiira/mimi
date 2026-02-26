"""Request/response schemas for supplier API."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict


class SupplierCreate(BaseModel):
    """Request body for creating a supplier."""

    name: str


class SupplierResponse(BaseModel):
    """Response body for a supplier."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    name: str
    created_at: datetime
    updated_at: datetime
