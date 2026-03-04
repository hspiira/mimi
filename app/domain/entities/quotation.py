"""Quotation domain entity. Links purchase request and supplier with amount and status."""

from __future__ import annotations

from dataclasses import dataclass, replace
from datetime import datetime

from app.domain.enums import (
    QUOTATION_STATUS_TRANSITIONS,
    QuotationStatus,
    can_transition,
)
from app.domain.events import DomainEvent, quotation_accepted
from app.domain.exceptions import TransitionViolationException
from app.domain.value_objects import Money


@dataclass(frozen=True, slots=True)
class Quotation:
    """Quotation: supplier offer for a purchase request.

    Status: PENDING → ACCEPTED or REJECTED. Exactly one accepted quotation
    is required before an LPO can be issued for that request.
    """

    id: str
    purchase_request_id: str
    supplier_id: str
    amount: Money
    status: QuotationStatus

    def accept(self, occurred_at: datetime) -> tuple[Quotation, DomainEvent]:
        """Transition to ACCEPTED. Returns new instance and event."""
        self._assert_transition(QuotationStatus.ACCEPTED)
        new = replace(self, status=QuotationStatus.ACCEPTED)
        return new, quotation_accepted(self.id, occurred_at)

    def reject(self) -> Quotation:
        """Transition to REJECTED. Returns new instance."""
        self._assert_transition(QuotationStatus.REJECTED)
        return replace(self, status=QuotationStatus.REJECTED)

    def _assert_transition(self, to_status: QuotationStatus) -> None:
        if not can_transition(self.status, to_status, QUOTATION_STATUS_TRANSITIONS):
            raise TransitionViolationException(
                f"Transition from {self.status.value!r} to {to_status.value!r} is not allowed",
                from_status=self.status.value,
                to_status=to_status.value,
            )

    def is_terminal(self) -> bool:
        """True if no further transitions are allowed."""
        return len(QUOTATION_STATUS_TRANSITIONS.get(self.status, set())) == 0
