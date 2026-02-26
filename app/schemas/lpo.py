"""Request/response schemas for LPO API."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict

from app.domain.enums import LpoStatus


class IssueLpoRequest(BaseModel):
    """Request body for issuing an LPO."""

    quotation_id: str


class LpoResponse(BaseModel):
    """Response body for an LPO."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    lpo_number: str
    quotation_id: str
    purchase_request_id: str
    supplier_id: str
    amount_minor: int
    currency: str
    status: LpoStatus
    issued_at: datetime | None
    created_at: datetime
    updated_at: datetime
