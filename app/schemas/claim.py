"""Request/response schemas for claim API."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict

from app.domain.enums import ClaimStatus


class ClaimCreate(BaseModel):
    """Request body for creating a claim."""

    lpo_id: str
    reference_number: str
    description: str = ""


class ClaimResponse(BaseModel):
    """Response body for a claim."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    lpo_id: str
    reference_number: str
    description: str
    status: ClaimStatus
    created_at: datetime
    updated_at: datetime
