"""Quotation ORM ↔ domain entity mapping."""

from app.domain.entities.quotation import Quotation as QuotationEntity
from app.domain.enums import QuotationStatus
from app.domain.value_objects import Money
from app.infrastructure.persistence.models.quotation import (
    Quotation as QuotationModel,
)


def quotation_to_entity(model: QuotationModel) -> QuotationEntity:
    """Map ORM model to domain entity."""
    return QuotationEntity(
        id=model.id,
        purchase_request_id=model.purchase_request_id,
        supplier_id=model.supplier_id,
        amount=Money(currency=model.currency, amount_minor=model.amount_minor),
        status=QuotationStatus(model.status),
    )


def update_quotation_orm_from_entity(
    model: QuotationModel, entity: QuotationEntity
) -> None:
    """Update ORM model in place from domain entity."""
    model.status = entity.status.value
