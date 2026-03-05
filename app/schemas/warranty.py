"""Request/response schemas for warranty API."""

from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field


class WarrantyCreate(BaseModel):
    asset_id: str
    start_date: date
    end_date: date
    status: str = Field(..., max_length=32)
    vendor_id: str | None = None
    warranty_type: str | None = Field(None, max_length=32)
    reference_number: str | None = Field(None, max_length=128)
    terms: str | None = None


class WarrantyUpdate(BaseModel):
    vendor_id: str | None = None
    warranty_type: str | None = None
    start_date: date | None = None
    end_date: date | None = None
    status: str | None = None
    reference_number: str | None = None
    terms: str | None = None


class WarrantyResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    asset_id: str
    vendor_id: str | None
    warranty_type: str | None
    start_date: date
    end_date: date
    status: str
    reference_number: str | None
    terms: str | None
    created_at: datetime
    updated_at: datetime
