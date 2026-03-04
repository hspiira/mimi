"""Claim domain entity. Links to LPO (e.g. insurance claim reference)."""

from __future__ import annotations

from dataclasses import dataclass, replace
from datetime import datetime

from app.domain.enums import CLAIM_STATUS_TRANSITIONS, ClaimStatus, can_transition
from app.domain.events import DomainEvent, claim_closed
from app.domain.exceptions import TransitionViolationException


@dataclass(frozen=True, slots=True)
class Claim:
    """Claim: reference (e.g. insurance) tied to an LPO."""

    id: str
    lpo_id: str
    reference_number: str
    description: str
    status: ClaimStatus

    def __post_init__(self) -> None:
        if not (self.reference_number and self.reference_number.strip()):
            raise ValueError("reference_number must be non-empty")

    def close(self, occurred_at: datetime) -> tuple[Claim, DomainEvent]:
        """Transition to CLOSED. Returns new instance and event."""
        self._assert_transition(ClaimStatus.CLOSED)
        new = replace(self, status=ClaimStatus.CLOSED)
        return new, claim_closed(self.id, occurred_at)

    def _assert_transition(self, to_status: ClaimStatus) -> None:
        if not can_transition(self.status, to_status, CLAIM_STATUS_TRANSITIONS):
            raise TransitionViolationException(
                f"Transition from {self.status.value!r} to {to_status.value!r} is not allowed",
                from_status=self.status.value,
                to_status=to_status.value,
            )

    def is_terminal(self) -> bool:
        """True if no further transitions are allowed."""
        return len(CLAIM_STATUS_TRANSITIONS.get(self.status, set())) == 0
