"""Purchase request ORM ↔ domain entity mapping."""

from app.domain.entities.purchase_request import PurchaseRequest as PurchaseRequestEntity
from app.domain.enums import PurchaseRequestStatus
from app.infrastructure.persistence.models.purchase_request import (
    PurchaseRequest as PurchaseRequestModel,
)


def purchase_request_to_entity(model: PurchaseRequestModel) -> PurchaseRequestEntity:
    """Map ORM model to domain entity."""
    return PurchaseRequestEntity(
        id=model.id,
        status=PurchaseRequestStatus(model.status),
        requester_ref=model.requester_ref,
        description=model.description or "",
    )


def update_purchase_request_orm_from_entity(
    model: PurchaseRequestModel, entity: PurchaseRequestEntity
) -> None:
    """Update ORM model in place from domain entity (e.g. after transition)."""
    model.status = entity.status.value
