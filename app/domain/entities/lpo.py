"""LPO domain entity. Aggregate root for LPO, deliveries, invoices, payments."""

from __future__ import annotations

from dataclasses import dataclass, replace
from datetime import datetime

from app.domain.enums import LPO_STATUS_TRANSITIONS, LpoStatus, can_transition
from app.domain.events import DomainEvent, lpo_closed, lpo_issued
from app.domain.exceptions import TransitionViolationException, ValidationException
from app.domain.value_objects import LpoNumber, Money


@dataclass(frozen=True, slots=True)
class Lpo:
    """Local Purchase Order: central commitment; number is immutable once issued.

    Aggregate root. Invariants: references exactly one approved quotation;
    cannot exceed quotation value; cannot be deleted after issuance.
    Status: ISSUED → PARTIALLY_DELIVERED / FULLY_DELIVERED → CLOSED.
    Use validate_delivery_total / validate_invoice_total when adding children.
    """

    id: str
    lpo_number: LpoNumber
    quotation_id: str
    purchase_request_id: str
    supplier_id: str
    amount: Money
    status: LpoStatus
    issued_at: datetime | None

    def issue(self, occurred_at: datetime) -> tuple[Lpo, DomainEvent]:
        """Set issued_at and status ISSUED if not already. Returns new instance and event."""
        if self.issued_at is not None:
            raise ValidationException("LPO is already issued", field="issued_at")
        new = replace(self, status=LpoStatus.ISSUED, issued_at=occurred_at)
        return new, lpo_issued(self.id, occurred_at)

    def mark_partially_delivered(self) -> Lpo:
        """Transition to PARTIALLY_DELIVERED. Returns new instance."""
        self._assert_transition(LpoStatus.PARTIALLY_DELIVERED)
        return replace(self, status=LpoStatus.PARTIALLY_DELIVERED)

    def mark_fully_delivered(self) -> Lpo:
        """Transition to FULLY_DELIVERED. Returns new instance."""
        self._assert_transition(LpoStatus.FULLY_DELIVERED)
        return replace(self, status=LpoStatus.FULLY_DELIVERED)

    def close(self, occurred_at: datetime) -> tuple[Lpo, DomainEvent]:
        """Transition to CLOSED. Returns new instance and event."""
        self._assert_transition(LpoStatus.CLOSED)
        new = replace(self, status=LpoStatus.CLOSED)
        return new, lpo_closed(self.id, occurred_at)

    def transition_to(self, new_status: LpoStatus) -> Lpo:
        """Transition to a new status if allowed. Returns new instance."""
        self._assert_transition(new_status)
        return replace(self, status=new_status)

    def _assert_transition(self, to_status: LpoStatus) -> None:
        if not can_transition(self.status, to_status, LPO_STATUS_TRANSITIONS):
            raise TransitionViolationException(
                f"Transition from {self.status.value!r} to {to_status.value!r} is not allowed",
                from_status=self.status.value,
                to_status=to_status.value,
            )

    def validate_delivery_total(
        self, current_delivered_total: Money, additional_delivery: Money
    ) -> None:
        """Raise ValidationException if current_delivered_total + additional_delivery exceeds LPO amount."""
        total_after = current_delivered_total + additional_delivery
        if total_after > self.amount:
            raise ValidationException(
                f"Total delivered would exceed LPO amount ({self.amount}; "
                f"current delivered {current_delivered_total}; additional {additional_delivery})",
                field="amount",
            )

    def is_terminal(self) -> bool:
        """True if no further transitions are allowed."""
        return len(LPO_STATUS_TRANSITIONS.get(self.status, set())) == 0
