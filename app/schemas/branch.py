"""Request/response schemas for branch API."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class BranchCreate(BaseModel):
    """Request body for creating a branch."""

    code: str = Field(..., min_length=1, max_length=32)
    name: str = Field(..., min_length=1, max_length=255)
    short_name: str | None = Field(None, max_length=64)
    address_line_1: str | None = Field(None, max_length=255)
    address_line_2: str | None = Field(None, max_length=255)
    city: str | None = Field(None, max_length=100)
    state_region: str | None = Field(None, max_length=100)
    postal_code: str | None = Field(None, max_length=20)
    country_iso: str | None = Field(None, max_length=3)
    timezone: str | None = Field(None, max_length=64)
    is_active: bool = True
    cost_center_code: str | None = Field(None, max_length=64)
    gl_location_code: str | None = Field(None, max_length=64)


class BranchUpdate(BaseModel):
    """Request body for partial update. Only provided fields are updated."""

    code: str | None = Field(None, min_length=1, max_length=32)
    name: str | None = Field(None, min_length=1, max_length=255)
    short_name: str | None = Field(None, max_length=64)
    address_line_1: str | None = Field(None, max_length=255)
    address_line_2: str | None = Field(None, max_length=255)
    city: str | None = Field(None, max_length=100)
    state_region: str | None = Field(None, max_length=100)
    postal_code: str | None = Field(None, max_length=20)
    country_iso: str | None = Field(None, max_length=3)
    timezone: str | None = Field(None, max_length=64)
    is_active: bool | None = None
    cost_center_code: str | None = Field(None, max_length=64)
    gl_location_code: str | None = Field(None, max_length=64)


class BranchResponse(BaseModel):
    """Response body for a branch."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    code: str
    name: str
    short_name: str | None
    address_line_1: str | None
    address_line_2: str | None
    city: str | None
    state_region: str | None
    postal_code: str | None
    country_iso: str | None
    timezone: str | None
    is_active: bool
    cost_center_code: str | None
    gl_location_code: str | None
    created_at: datetime
    updated_at: datetime
