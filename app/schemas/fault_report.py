"""Request/response schemas for fault report API."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class FaultReportCreate(BaseModel):
    fault_number: str = Field(..., min_length=1, max_length=64)
    asset_id: str
    title: str = Field(..., min_length=1, max_length=255)
    reported_at: datetime | None = None
    reported_by_user_id: str | None = None
    reported_by_contact: str | None = Field(None, max_length=255)
    branch_id: str | None = None
    description: str | None = None
    fault_type: str | None = Field(None, max_length=32)
    severity: str | None = Field(None, max_length=32)
    status: str = Field("draft", max_length=32)
    resolution_notes: str | None = None


class FaultReportUpdate(BaseModel):
    title: str | None = Field(None, max_length=255)
    description: str | None = None
    fault_type: str | None = None
    severity: str | None = None
    status: str | None = None
    resolved_at: datetime | None = None
    closed_at: datetime | None = None
    resolution_notes: str | None = None


class FaultReportResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    fault_number: str
    asset_id: str
    reported_at: datetime
    reported_by_user_id: str | None
    reported_by_contact: str | None
    branch_id: str | None
    title: str
    description: str | None
    fault_type: str | None
    severity: str | None
    status: str
    resolved_at: datetime | None
    closed_at: datetime | None
    resolution_notes: str | None
    created_at: datetime
    updated_at: datetime
