"""Request/response schemas for purchase request API."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict

from app.domain.enums import PurchaseRequestStatus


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
