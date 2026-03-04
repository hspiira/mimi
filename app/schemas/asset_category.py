"""Request/response schemas for asset category API."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class AssetCategoryCreate(BaseModel):
    """Request body for creating an asset category."""

    code: str = Field(..., min_length=1, max_length=32)
    name: str = Field(..., min_length=1, max_length=255)
    description: str | None = None
    parent_id: str | None = None
    asset_type: str = Field(..., min_length=1, max_length=32)
    is_taggable: bool = True
    requires_serial: bool = False
    default_depreciation_method: str | None = Field(None, max_length=32)
    default_useful_life_years: float | None = Field(None, ge=0)


class AssetCategoryUpdate(BaseModel):
    """Request body for partial update. Only provided fields are updated."""

    code: str | None = Field(None, min_length=1, max_length=32)
    name: str | None = Field(None, min_length=1, max_length=255)
    description: str | None = None
    parent_id: str | None = None
    asset_type: str | None = Field(None, min_length=1, max_length=32)
    is_taggable: bool | None = None
    requires_serial: bool | None = None
    default_depreciation_method: str | None = Field(None, max_length=32)
    default_useful_life_years: float | None = Field(None, ge=0)


class AssetCategoryResponse(BaseModel):
    """Response body for an asset category."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    code: str
    name: str
    description: str | None
    parent_id: str | None
    asset_type: str
    is_taggable: bool
    requires_serial: bool
    default_depreciation_method: str | None
    default_useful_life_years: float | None
    created_at: datetime
    updated_at: datetime
