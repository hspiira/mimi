"""Invoice ORM ↔ domain entity mapping."""

from app.domain.entities.invoice import Invoice as InvoiceEntity
from app.domain.enums import InvoiceStatus
from app.domain.value_objects import Money
from app.infrastructure.persistence.models.invoice import (
    Invoice as InvoiceModel,
)


def invoice_to_entity(model: InvoiceModel) -> InvoiceEntity:
    """Map ORM model to domain entity."""
    return InvoiceEntity(
        id=model.id,
        lpo_id=model.lpo_id,
        amount=Money(currency=model.currency, amount_minor=model.amount_minor),
        status=InvoiceStatus(model.status),
    )


def update_invoice_orm_from_entity(
    model: InvoiceModel, entity: InvoiceEntity
) -> None:
    """Update ORM model in place from domain entity."""
    model.status = entity.status.value
