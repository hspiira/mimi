"""DTOs for repair order use cases."""

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class RepairOrderStatusHistoryResult:
    id: str
    repair_order_id: str
    from_status: str | None
    to_status: str
    effective_at: datetime
    changed_by: str | None
    notes: str | None
    created_at: datetime


@dataclass(frozen=True)
class RepairSparePartUsageResult:
    id: str
    repair_order_id: str
    spare_part_id: str
    quantity: float
    unit_cost_amount: float | None
    unit_cost_currency: str | None
    total_cost_amount: float | None
    notes: str | None
    created_at: datetime


@dataclass(frozen=True)
class RepairOrderResult:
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


@dataclass(frozen=True)
class RepairOrderCreate:
    repair_number: str
    asset_id: str
    repair_type: str
    fault_report_id: str | None = None
    vendor_id: str | None = None
    vendor_reference: str | None = None
    status: str = "draft"
    estimated_cost_amount: float | None = None
    estimated_cost_currency: str | None = None
    branch_id: str | None = None
    notes: str | None = None
    created_by: str | None = None
    updated_by: str | None = None


@dataclass(frozen=True)
class RepairOrderUpdate:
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
    updated_by: str | None = None


@dataclass(frozen=True)
class RepairSparePartUsageCreate:
    repair_order_id: str
    spare_part_id: str
    quantity: float
    unit_cost_amount: float | None = None
    unit_cost_currency: str | None = None
    total_cost_amount: float | None = None
    notes: str | None = None
