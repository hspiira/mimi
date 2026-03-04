"""Purchase request domain entity. Aggregate root for the request lifecycle."""

from __future__ import annotations

from dataclasses import dataclass, replace
from datetime import datetime

from app.domain.enums import (
    PURCHASE_REQUEST_TRANSITIONS,
    PurchaseRequestStatus,
    can_transition,
)
from app.domain.events import DomainEvent, purchase_request_approved, purchase_request_lpo_issued, purchase_request_submitted
from app.domain.exceptions import TransitionViolationException


@dataclass(frozen=True, slots=True)
class PurchaseRequest:
    """Purchase request: requester, description, status-driven lifecycle.

    Aggregate root. Lifecycle: DRAFT → SUBMITTED → QUOTATIONS_RECEIVED → APPROVED
    → LPO_ISSUED → CLOSED. Invariants: cannot be approved without at least one
    accepted quotation (enforced in use case); cannot be modified after LPO
    issuance unless reopened.
    """

    id: str
    status: PurchaseRequestStatus
    requester_ref: str
    description: str

    def __post_init__(self) -> None:
        if not (self.requester_ref and self.requester_ref.strip()):
            raise ValueError("requester_ref must be non-empty")

    def submit(self, occurred_at: datetime) -> tuple["PurchaseRequest", DomainEvent]:
        """Transition to SUBMITTED. Returns new instance and event."""
        self._assert_transition(PurchaseRequestStatus.SUBMITTED)
        new = replace(self, status=PurchaseRequestStatus.SUBMITTED)
        return new, purchase_request_submitted(self.id, occurred_at)

    def approve(self, occurred_at: datetime) -> tuple["PurchaseRequest", DomainEvent]:
        """Transition to APPROVED. Call only when at least one quotation is accepted (use case enforces)."""
        self._assert_transition(PurchaseRequestStatus.APPROVED)
        new = replace(self, status=PurchaseRequestStatus.APPROVED)
        return new, purchase_request_approved(self.id, occurred_at)

    def mark_lpo_issued(self, occurred_at: datetime) -> tuple["PurchaseRequest", DomainEvent]:
        """Transition to LPO_ISSUED after an LPO has been created for this request."""
        self._assert_transition(PurchaseRequestStatus.LPO_ISSUED)
        new = replace(self, status=PurchaseRequestStatus.LPO_ISSUED)
        return new, purchase_request_lpo_issued(self.id, occurred_at)

    def transition_to(
        self, new_status: PurchaseRequestStatus
    ) -> "PurchaseRequest":
        """Transition to a new status if allowed. Returns new instance; no event (generic transition)."""
        self._assert_transition(new_status)
        return replace(self, status=new_status)

    def _assert_transition(self, to_status: PurchaseRequestStatus) -> None:
        if not can_transition(self.status, to_status, PURCHASE_REQUEST_TRANSITIONS):
            raise TransitionViolationException(
                f"Transition from {self.status.value!r} to {to_status.value!r} is not allowed",
                from_status=self.status.value,
                to_status=to_status.value,
            )

    def is_terminal(self) -> bool:
        """True if no further transitions are allowed."""
        return len(PURCHASE_REQUEST_TRANSITIONS.get(self.status, set())) == 0
