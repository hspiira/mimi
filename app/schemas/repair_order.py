"""Request/response schemas for repair order API."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class RepairOrderCreate(BaseModel):
    repair_number: str = Field(..., min_length=1, max_length=64)
    asset_id: str
    repair_type: str = Field(..., max_length=32)
    fault_report_id: str | None = None
    vendor_id: str | None = None
    vendor_reference: str | None = Field(None, max_length=128)
    status: str = Field("draft", max_length=32)
    estimated_cost_amount: float | None = None
    estimated_cost_currency: str | None = Field(None, max_length=3)
    branch_id: str | None = None
    notes: str | None = None


class RepairOrderUpdate(BaseModel):
    status: str | None = None
    vendor_id: str | None = None
    vendor_reference: str | None = None
    approved_at: datetime | None = None
    started_at: datetime | None = None
    completed_at: datetime | None = None
    estimated_cost_amount: float | None = None
    estimated_cost_currency: str | None = None
    actual_cost_amount: float | None = None
    actual_cost_currency: str | None = None
    branch_id: str | None = None
    notes: str | None = None


class RepairOrderResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    repair_number: str
    asset_id: str
    fault_report_id: str | None
    repair_type: str
    status: str
    vendor_id: str | None
    vendor_reference: str | None
    requested_at: datetime
    approved_at: datetime | None
    started_at: datetime | None
    completed_at: datetime | None
    estimated_cost_amount: float | None
    estimated_cost_currency: str | None
    actual_cost_amount: float | None
    actual_cost_currency: str | None
    branch_id: str | None
    notes: str | None
    created_at: datetime
    updated_at: datetime


class RepairOrderStatusHistoryResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    repair_order_id: str
    from_status: str | None
    to_status: str
    effective_at: datetime
    changed_by: str | None
    notes: str | None
    created_at: datetime


class RepairSparePartUsageCreate(BaseModel):
    spare_part_id: str
    quantity: float = Field(..., gt=0)
    unit_cost_amount: float | None = None
    unit_cost_currency: str | None = Field(None, max_length=3)
    total_cost_amount: float | None = None
    notes: str | None = None


class RepairSparePartUsageResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    repair_order_id: str
    spare_part_id: str
    quantity: float
    unit_cost_amount: float | None
    unit_cost_currency: str | None
    total_cost_amount: float | None
    notes: str | None
    created_at: datetime
