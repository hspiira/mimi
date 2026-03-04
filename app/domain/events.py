"""Domain events. Emitted when something meaningful happens in the domain.

The application layer can persist and/or publish these for audit, integration,
and downstream consumers. Entity transition methods return (new_entity, event).
"""

from dataclasses import dataclass
from datetime import datetime
from typing import Any


@dataclass(frozen=True, slots=True)
class DomainEvent:
    """Base for all domain events."""

    entity_type: str
    entity_id: str
    occurred_at: datetime
    payload: dict[str, Any]

    @property
    def event_type(self) -> str:
        """Short name for the event (e.g. 'purchase_request.submitted')."""
        action = self.payload.get("action", "changed")
        return f"{self.entity_type}.{action}"


# ---------------------------------------------------------------------------
# Factory functions (return DomainEvent with correct entity_type and action)
# ---------------------------------------------------------------------------


def purchase_request_submitted(entity_id: str, occurred_at: datetime) -> DomainEvent:
    return DomainEvent(
        entity_type="purchase_request",
        entity_id=entity_id,
        occurred_at=occurred_at,
        payload={"action": "submitted"},
    )


def purchase_request_approved(entity_id: str, occurred_at: datetime) -> DomainEvent:
    return DomainEvent(
        entity_type="purchase_request",
        entity_id=entity_id,
        occurred_at=occurred_at,
        payload={"action": "approved"},
    )


def purchase_request_lpo_issued(entity_id: str, occurred_at: datetime) -> DomainEvent:
    return DomainEvent(
        entity_type="purchase_request",
        entity_id=entity_id,
        occurred_at=occurred_at,
        payload={"action": "lpo_issued"},
    )


def quotation_accepted(entity_id: str, occurred_at: datetime) -> DomainEvent:
    return DomainEvent(
        entity_type="quotation",
        entity_id=entity_id,
        occurred_at=occurred_at,
        payload={"action": "accepted"},
    )


def lpo_issued(entity_id: str, occurred_at: datetime) -> DomainEvent:
    return DomainEvent(
        entity_type="lpo",
        entity_id=entity_id,
        occurred_at=occurred_at,
        payload={"action": "issued"},
    )


def lpo_closed(entity_id: str, occurred_at: datetime) -> DomainEvent:
    return DomainEvent(
        entity_type="lpo",
        entity_id=entity_id,
        occurred_at=occurred_at,
        payload={"action": "closed"},
    )


def delivery_recorded(entity_id: str, occurred_at: datetime) -> DomainEvent:
    return DomainEvent(
        entity_type="delivery_note",
        entity_id=entity_id,
        occurred_at=occurred_at,
        payload={"action": "recorded"},
    )


def invoice_paid(entity_id: str, occurred_at: datetime) -> DomainEvent:
    return DomainEvent(
        entity_type="invoice",
        entity_id=entity_id,
        occurred_at=occurred_at,
        payload={"action": "paid"},
    )


def payment_recorded(entity_id: str, occurred_at: datetime) -> DomainEvent:
    return DomainEvent(
        entity_type="payment",
        entity_id=entity_id,
        occurred_at=occurred_at,
        payload={"action": "recorded"},
    )


def budget_reservation_created(entity_id: str, occurred_at: datetime) -> DomainEvent:
    return DomainEvent(
        entity_type="budget_reservation",
        entity_id=entity_id,
        occurred_at=occurred_at,
        payload={"action": "created"},
    )


def budget_closed(entity_id: str, occurred_at: datetime) -> DomainEvent:
    return DomainEvent(
        entity_type="budget",
        entity_id=entity_id,
        occurred_at=occurred_at,
        payload={"action": "closed"},
    )


def claim_closed(entity_id: str, occurred_at: datetime) -> DomainEvent:
    return DomainEvent(
        entity_type="claim",
        entity_id=entity_id,
        occurred_at=occurred_at,
        payload={"action": "closed"},
    )


__all__ = [
    "DomainEvent",
    "purchase_request_submitted",
    "purchase_request_approved",
    "purchase_request_lpo_issued",
    "quotation_accepted",
    "lpo_issued",
    "lpo_closed",
    "delivery_recorded",
    "invoice_paid",
    "payment_recorded",
    "budget_reservation_created",
    "budget_closed",
    "claim_closed",
]
