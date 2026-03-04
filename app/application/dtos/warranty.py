"""DTOs for warranty use cases."""

from dataclasses import dataclass
from datetime import date, datetime


@dataclass(frozen=True)
class WarrantyResult:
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


@dataclass(frozen=True)
class WarrantyCreate:
    asset_id: str
    start_date: date
    end_date: date
    status: str
    vendor_id: str | None = None
    warranty_type: str | None = None
    reference_number: str | None = None
    terms: str | None = None


@dataclass(frozen=True)
class WarrantyUpdate:
    vendor_id: str | None = None
    warranty_type: str | None = None
    start_date: date | None = None
    end_date: date | None = None
    status: str | None = None
    reference_number: str | None = None
    terms: str | None = None
