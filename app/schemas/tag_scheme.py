"""Request/response schemas for tag scheme API."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class TagSchemeCreate(BaseModel):
    """Request body for creating a tag scheme."""

    code: str = Field(..., min_length=1, max_length=32)
    name: str = Field(..., min_length=1, max_length=255)
    format_pattern: str | None = Field(None, max_length=128)
    prefix: str | None = Field(None, max_length=16)
    length_min: int | None = Field(None, ge=0)
    length_max: int | None = Field(None, ge=0)
    is_active: bool = True


class TagSchemeUpdate(BaseModel):
    """Request body for partial update. Only provided fields are updated."""

    code: str | None = Field(None, min_length=1, max_length=32)
    name: str | None = Field(None, min_length=1, max_length=255)
    format_pattern: str | None = Field(None, max_length=128)
    prefix: str | None = Field(None, max_length=16)
    length_min: int | None = Field(None, ge=0)
    length_max: int | None = Field(None, ge=0)
    is_active: bool | None = None


class TagSchemeResponse(BaseModel):
    """Response body for a tag scheme."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    code: str
    name: str
    format_pattern: str | None
    prefix: str | None
    length_min: int | None
    length_max: int | None
    is_active: bool
    created_at: datetime
    updated_at: datetime
