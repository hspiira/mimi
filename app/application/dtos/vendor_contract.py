"""DTOs for vendor contract, SLA, SLA instance, and performance metric."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal


# ----- VendorContract -----


@dataclass(frozen=True)
class VendorContractResult:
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


@dataclass(frozen=True)
class VendorContractCreate:
    contract_number: str
    vendor_id: str
    contract_type: str
    start_date: date
    end_date: date
    status: str = "ACTIVE"
    document_ref: str | None = None
    notes: str | None = None


@dataclass(frozen=True)
class VendorContractUpdate:
    status: str | None = None
    document_ref: str | None = None
    notes: str | None = None


# ----- VendorSLA -----


@dataclass(frozen=True)
class VendorSLAResult:
    id: str
    vendor_contract_id: str
    sla_type: str
    target_minutes: int | None
    severity_level: str | None
    created_at: datetime
    updated_at: datetime


@dataclass(frozen=True)
class VendorSLACreate:
    vendor_contract_id: str
    sla_type: str
    target_minutes: int | None = None
    severity_level: str | None = None


# ----- VendorSLAInstance -----


@dataclass(frozen=True)
class VendorSLAInstanceResult:
    id: str
    vendor_sla_id: str
    repair_order_id: str | None
    started_at: datetime
    due_at: datetime | None
    completed_at: datetime | None
    status: str
    created_at: datetime


@dataclass(frozen=True)
class VendorSLAInstanceCreate:
    vendor_sla_id: str
    repair_order_id: str | None = None
    due_at: datetime | None = None
    status: str = "PENDING"


# ----- VendorPerformanceMetric -----


@dataclass(frozen=True)
class VendorPerformanceMetricResult:
    id: str
    vendor_id: str
    metric_type: str
    period_start: date
    period_end: date
    value: Decimal | None
    count_met: int | None
    count_total: int | None
    created_at: datetime


@dataclass(frozen=True)
class VendorPerformanceMetricCreate:
    vendor_id: str
    metric_type: str
    period_start: date
    period_end: date
    value: Decimal | None = None
    count_met: int | None = None
    count_total: int | None = None
