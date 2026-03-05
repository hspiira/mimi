"""DTOs for invoice use cases."""

from dataclasses import dataclass
from datetime import datetime

from app.domain.enums import InvoiceStatus


@dataclass(frozen=True)
class InvoiceResult:
    """Invoice read-model."""

    id: str
    lpo_id: str
    amount_minor: int
    currency: str
    status: InvoiceStatus
    created_at: datetime
    updated_at: datetime


@dataclass(frozen=True)
class InvoiceCreate:
    """Input for creating an invoice."""

    lpo_id: str
    amount_minor: int
    currency: str
