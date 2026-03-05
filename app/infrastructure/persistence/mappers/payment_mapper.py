"""Payment ORM ↔ domain entity mapping."""

from app.domain.entities.payment import Payment as PaymentEntity
from app.domain.enums import PaymentStatus
from app.domain.value_objects import Money
from app.infrastructure.persistence.models.payment import (
    Payment as PaymentModel,
)


def payment_to_entity(model: PaymentModel) -> PaymentEntity:
    """Map ORM model to domain entity."""
    return PaymentEntity(
        id=model.id,
        invoice_id=model.invoice_id,
        amount=Money(currency=model.currency, amount_minor=model.amount_minor),
        status=PaymentStatus(model.status),
        paid_at=model.paid_at,
    )
