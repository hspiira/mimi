"""DTOs for payment use cases."""

from dataclasses import dataclass
from datetime import datetime

from app.domain.enums import PaymentStatus


@dataclass(frozen=True)
class PaymentResult:
    """Payment read-model."""

    id: str
    invoice_id: str
    amount_minor: int
    currency: str
    status: PaymentStatus
    paid_at: datetime | None
    created_at: datetime
    updated_at: datetime


@dataclass(frozen=True)
class PaymentCreate:
    """Input for creating a payment."""

    invoice_id: str
    amount_minor: int
    currency: str
