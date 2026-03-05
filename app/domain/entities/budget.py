"""Budget and budget reservation domain entities. Budget is aggregate root."""

from __future__ import annotations

from dataclasses import dataclass, replace
from datetime import datetime

from app.domain.enums import BUDGET_STATUS_TRANSITIONS, BudgetStatus, can_transition
from app.domain.events import DomainEvent, budget_closed
from app.domain.exceptions import TransitionViolationException, ValidationException
from app.domain.value_objects import Money


@dataclass(frozen=True, slots=True)
class Budget:
    """Budget pool. Aggregate root. Total reservations cannot exceed amount."""

    id: str
    name: str
    amount: Money
    status: BudgetStatus

    def __post_init__(self) -> None:
        if not (self.name and self.name.strip()):
            raise ValueError("Budget name must be non-empty")

    def close(self, occurred_at: datetime) -> tuple[Budget, DomainEvent]:
        """Transition to CLOSED. Returns new instance and event."""
        self._assert_transition(BudgetStatus.CLOSED)
        new = replace(self, status=BudgetStatus.CLOSED)
        return new, budget_closed(self.id, occurred_at)

    def _assert_transition(self, to_status: BudgetStatus) -> None:
        if not can_transition(self.status, to_status, BUDGET_STATUS_TRANSITIONS):
            raise TransitionViolationException(
                f"Transition from {self.status.value!r} to {to_status.value!r} is not allowed",
                from_status=self.status.value,
                to_status=to_status.value,
            )

    def validate_reservation(
        self, current_reserved_total: Money, additional_reservation: Money
    ) -> None:
        """Raise ValidationException if current_reserved_total + additional_reservation exceeds budget amount."""
        total_after = current_reserved_total + additional_reservation
        if total_after > self.amount:
            raise ValidationException(
                f"Total reserved would exceed budget amount ({self.amount}; "
                f"current reserved {current_reserved_total}; additional {additional_reservation})",
                field="amount",
            )

    def is_terminal(self) -> bool:
        """True if no further transitions are allowed."""
        return len(BUDGET_STATUS_TRANSITIONS.get(self.status, set())) == 0


@dataclass(frozen=True, slots=True)
class BudgetReservation:
    """Reservation of budget against an LPO. Child of Budget aggregate."""

    id: str
    budget_id: str
    lpo_id: str
    amount: Money
