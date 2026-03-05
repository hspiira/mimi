"""Payment domain entity. Records payment against an invoice."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from app.domain.enums import PaymentStatus
from app.domain.value_objects import Money


@dataclass(frozen=True, slots=True)
class Payment:
    """Payment: amount paid against an invoice.

    Invariant: cannot exceed invoice amount (enforced at creation via
    Invoice.validate_payment_total). Partial payments allowed. Status: RECORDED only.
    """

    id: str
    invoice_id: str
    amount: Money
    status: PaymentStatus
    paid_at: datetime | None
