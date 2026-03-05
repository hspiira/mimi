"""Request/response schemas for cost center API."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class CostCenterCreate(BaseModel):
    """Request body for creating a cost center."""

    code: str = Field(..., min_length=1, max_length=32)
    name: str = Field(..., min_length=1, max_length=255)
    description: str | None = None
    parent_id: str | None = None
    branch_id: str | None = None
    is_active: bool = True
    gl_code: str | None = Field(None, max_length=64)


class CostCenterUpdate(BaseModel):
    """Request body for partial update. Only provided fields are updated."""

    code: str | None = Field(None, min_length=1, max_length=32)
    name: str | None = Field(None, min_length=1, max_length=255)
    description: str | None = None
    parent_id: str | None = None
    branch_id: str | None = None
    is_active: bool | None = None
    gl_code: str | None = Field(None, max_length=64)


class CostCenterResponse(BaseModel):
    """Response body for a cost center."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    code: str
    name: str
    description: str | None
    parent_id: str | None
    branch_id: str | None
    is_active: bool
    gl_code: str | None
    created_at: datetime
    updated_at: datetime
