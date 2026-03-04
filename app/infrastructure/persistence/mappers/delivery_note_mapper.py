"""Delivery note ORM ↔ domain entity mapping."""

from app.domain.entities.delivery_note import DeliveryNote as DeliveryNoteEntity
from app.domain.enums import DeliveryNoteStatus
from app.domain.value_objects import Money
from app.infrastructure.persistence.models.delivery_note import (
    DeliveryNote as DeliveryNoteModel,
)


def delivery_note_to_entity(model: DeliveryNoteModel) -> DeliveryNoteEntity:
    """Map ORM model to domain entity."""
    return DeliveryNoteEntity(
        id=model.id,
        lpo_id=model.lpo_id,
        amount=Money(currency=model.currency, amount_minor=model.amount_minor),
        status=DeliveryNoteStatus(model.status),
        delivered_at=model.delivered_at,
    )
