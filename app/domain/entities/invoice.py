"""Invoice domain entity. Billing against an LPO."""

from __future__ import annotations

from dataclasses import dataclass, replace
from datetime import datetime

from app.domain.enums import INVOICE_STATUS_TRANSITIONS, InvoiceStatus, can_transition
from app.domain.events import DomainEvent, invoice_paid
from app.domain.exceptions import TransitionViolationException, ValidationException
from app.domain.value_objects import Money


@dataclass(frozen=True, slots=True)
class Invoice:
    """Invoice: amount billed against an LPO.

    Invariant: cannot exceed delivered value (enforced at creation in use case).
    Partial invoicing allowed. Status: RECORDED → PAID.
    """

    id: str
    lpo_id: str
    amount: Money
    status: InvoiceStatus

    def mark_paid(self, occurred_at: datetime) -> tuple[Invoice, DomainEvent]:
        """Transition to PAID. Returns new instance and event."""
        self._assert_transition(InvoiceStatus.PAID)
        new = replace(self, status=InvoiceStatus.PAID)
        return new, invoice_paid(self.id, occurred_at)

    def _assert_transition(self, to_status: InvoiceStatus) -> None:
        if not can_transition(self.status, to_status, INVOICE_STATUS_TRANSITIONS):
            raise TransitionViolationException(
                f"Transition from {self.status.value!r} to {to_status.value!r} is not allowed",
                from_status=self.status.value,
                to_status=to_status.value,
            )

    def validate_payment_total(
        self, current_paid_total: Money, additional_payment: Money
    ) -> None:
        """Raise ValidationException if current_paid_total + additional_payment exceeds invoice amount."""
        total_after = current_paid_total + additional_payment
        if total_after > self.amount:
            raise ValidationException(
                f"Total paid would exceed invoice amount ({self.amount}; "
                f"current paid {current_paid_total}; additional {additional_payment})",
                field="amount",
            )

    def is_terminal(self) -> bool:
        """True if no further transitions are allowed."""
        return len(INVOICE_STATUS_TRANSITIONS.get(self.status, set())) == 0
