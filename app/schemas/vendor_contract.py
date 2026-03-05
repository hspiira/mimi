"""Request/response schemas for vendor contract, SLA, and performance metric API."""

from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field


# ----- VendorContract -----


class VendorContractCreate(BaseModel):
    contract_number: str = Field(..., max_length=64)
    vendor_id: str
    contract_type: str = Field(..., max_length=32)
    start_date: date
    end_date: date
    status: str = Field("ACTIVE", max_length=32)
    document_ref: str | None = Field(None, max_length=255)
    notes: str | None = None


class VendorContractUpdate(BaseModel):
    status: str | None = Field(None, max_length=32)
    document_ref: str | None = Field(None, max_length=255)
    notes: str | None = None


class VendorContractResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    contract_number: str
    vendor_id: str
    contract_type: str
    start_date: date
    end_date: date
    status: str
    document_ref: str | None
    notes: str | None
    created_at: datetime
    updated_at: datetime


# ----- VendorSLA -----


class VendorSLACreate(BaseModel):
    sla_type: str = Field(..., max_length=32)
    target_minutes: int | None = None
    severity_level: str | None = Field(None, max_length=32)


class VendorSLAResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    vendor_contract_id: str
    sla_type: str
    target_minutes: int | None
    severity_level: str | None
    created_at: datetime
    updated_at: datetime


# ----- VendorSLAInstance -----


class VendorSLAInstanceCreate(BaseModel):
    repair_order_id: str | None = None
    due_at: datetime | None = None
    status: str = Field("PENDING", max_length=32)


class VendorSLAInstanceResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    vendor_sla_id: str
    repair_order_id: str | None
    started_at: datetime
    due_at: datetime | None
    completed_at: datetime | None
    status: str
    created_at: datetime


# ----- VendorPerformanceMetric -----


class VendorPerformanceMetricCreate(BaseModel):
    metric_type: str = Field(..., max_length=32)
    period_start: date
    period_end: date
    value: float | None = None
    count_met: int | None = None
    count_total: int | None = None


class VendorPerformanceMetricResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    vendor_id: str
    metric_type: str
    period_start: date
    period_end: date
    value: float | None
    count_met: int | None
    count_total: int | None
    created_at: datetime
