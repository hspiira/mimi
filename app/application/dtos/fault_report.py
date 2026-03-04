"""DTOs for fault report use cases."""

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class FaultReportResult:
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


@dataclass(frozen=True)
class FaultReportCreate:
    fault_number: str
    asset_id: str
    title: str
    reported_at: datetime | None = None
    reported_by_user_id: str | None = None
    reported_by_contact: str | None = None
    branch_id: str | None = None
    description: str | None = None
    fault_type: str | None = None
    severity: str | None = None
    status: str = "draft"
    resolution_notes: str | None = None
    created_by: str | None = None
    updated_by: str | None = None


@dataclass(frozen=True)
class FaultReportUpdate:
    title: str | None = None
    description: str | None = None
    fault_type: str | None = None
    severity: str | None = None
    status: str | None = None
    resolved_at: datetime | None = None
    closed_at: datetime | None = None
    resolution_notes: str | None = None
    updated_by: str | None = None
