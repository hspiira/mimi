"""LPO ORM ↔ domain entity mapping."""

from app.domain.entities.lpo import Lpo as LpoEntity
from app.domain.enums import LpoStatus
from app.domain.value_objects import LpoNumber, Money
from app.infrastructure.persistence.models.lpo import Lpo as LpoModel


def lpo_to_entity(model: LpoModel) -> LpoEntity:
    """Map ORM model to domain entity."""
    return LpoEntity(
        id=model.id,
        lpo_number=LpoNumber.parse(model.lpo_number),
        quotation_id=model.quotation_id,
        purchase_request_id=model.purchase_request_id,
        supplier_id=model.supplier_id,
        amount=Money(currency=model.currency, amount_minor=model.amount_minor),
        status=LpoStatus(model.status),
        issued_at=model.issued_at,
    )


def update_lpo_orm_from_entity(model: LpoModel, entity: LpoEntity) -> None:
    """Update ORM model in place from domain entity."""
    model.status = entity.status.value
    model.issued_at = entity.issued_at
