"""Request/response schemas for delivery note API."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict

from app.domain.enums import DeliveryNoteStatus


class DeliveryNoteCreate(BaseModel):
    """Request body for creating a delivery note."""

    lpo_id: str
    amount_minor: int
    currency: str


class DeliveryNoteResponse(BaseModel):
    """Response body for a delivery note."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    lpo_id: str
    amount_minor: int
    currency: str
    status: DeliveryNoteStatus
    delivered_at: datetime | None
    created_at: datetime
    updated_at: datetime
