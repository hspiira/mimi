"""Budget and budget reservation ORM ↔ domain entity mapping."""

from app.domain.entities.budget import (
    Budget as BudgetEntity,
    BudgetReservation as BudgetReservationEntity,
)
from app.domain.enums import BudgetStatus
from app.domain.value_objects import Money
from app.infrastructure.persistence.models.budget import (
    Budget as BudgetModel,
    BudgetReservation as BudgetReservationModel,
)


def budget_to_entity(model: BudgetModel) -> BudgetEntity:
    """Map ORM model to domain entity."""
    return BudgetEntity(
        id=model.id,
        name=model.name,
        amount=Money(currency=model.currency, amount_minor=model.amount_minor),
        status=BudgetStatus(model.status),
    )


def budget_reservation_to_entity(
    model: BudgetReservationModel,
    currency: str,
) -> BudgetReservationEntity:
    """Map ORM model to domain entity. Currency comes from the parent budget."""
    return BudgetReservationEntity(
        id=model.id,
        budget_id=model.budget_id,
        lpo_id=model.lpo_id,
        amount=Money(currency=currency, amount_minor=model.amount_minor),
    )


def update_budget_orm_from_entity(model: BudgetModel, entity: BudgetEntity) -> None:
    """Update ORM model in place from domain entity."""
    model.status = entity.status.value
