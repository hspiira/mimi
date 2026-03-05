"""Claim ORM ↔ domain entity mapping."""

from app.domain.entities.claim import Claim as ClaimEntity
from app.domain.enums import ClaimStatus
from app.infrastructure.persistence.models.claim import Claim as ClaimModel


def claim_to_entity(model: ClaimModel) -> ClaimEntity:
    """Map ORM model to domain entity."""
    return ClaimEntity(
        id=model.id,
        lpo_id=model.lpo_id,
        reference_number=model.reference_number,
        description=model.description or "",
        status=ClaimStatus(model.status),
    )


def update_claim_orm_from_entity(model: ClaimModel, entity: ClaimEntity) -> None:
    """Update ORM model in place from domain entity."""
    model.status = entity.status.value
