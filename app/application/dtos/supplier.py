"""DTOs for supplier use cases."""

from dataclasses import dataclass
from datetime import datetime

from app.domain.enums import SupplierStatus


@dataclass(frozen=True)
class SupplierResult:
    """Supplier read-model (result of get_by_id, list, create, update)."""

    id: str
    name: str
    status: SupplierStatus
    code: str | None
    contact_email: str | None
    contact_phone: str | None
    address: str | None
    tax_id: str | None
    default_currency: str | None
    notes: str | None
    created_at: datetime
    updated_at: datetime


@dataclass(frozen=True)
class SupplierCreate:
    """Input for creating a supplier. Name required; status defaults to ACTIVE."""

    name: str
    code: str | None = None
    contact_email: str | None = None
    contact_phone: str | None = None
    address: str | None = None
    tax_id: str | None = None
    default_currency: str | None = None
    notes: str | None = None


@dataclass(frozen=True)
class SupplierUpdate:
    """Input for updating a supplier. Only provided fields are updated."""

    name: str | None = None
    status: SupplierStatus | None = None
    code: str | None = None
    contact_email: str | None = None
    contact_phone: str | None = None
    address: str | None = None
    tax_id: str | None = None
    default_currency: str | None = None
    notes: str | None = None
