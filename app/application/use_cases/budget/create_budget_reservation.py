"""Create budget reservation use case. Enforces reservation <= budget via domain entity."""

from app.application.dtos.budget import BudgetReservationCreate, BudgetReservationResult
from app.application.interfaces.repositories import (
    IBudgetRepository,
    IBudgetReservationRepository,
    ILpoRepository,
)
from app.domain.enums import BudgetStatus
from app.domain.exceptions import ResourceNotFoundException, ValidationException
from app.domain.value_objects import Money


class CreateBudgetReservationUseCase:
    """Creates a budget reservation. Uses Budget.validate_reservation for invariant."""

    def __init__(
        self,
        reservation_repo: IBudgetReservationRepository,
        budget_repo: IBudgetRepository,
        lpo_repo: ILpoRepository,
    ) -> None:
        self._reservation_repo = reservation_repo
        self._budget_repo = budget_repo
        self._lpo_repo = lpo_repo

    async def execute(self, data: BudgetReservationCreate) -> BudgetReservationResult:
        """Create reservation if total reserved + amount <= budget (entity validation); amount <= LPO."""
        if data.amount_minor <= 0:
            raise ValidationException(
                "Reservation amount must be positive",
                field="amount_minor",
            )
        budget_entity = await self._budget_repo.get_entity_by_id(data.budget_id)
        if budget_entity is None:
            raise ResourceNotFoundException("Budget", data.budget_id)
        if budget_entity.status != BudgetStatus.ACTIVE:
            raise ValidationException(
                "Cannot reserve against a closed budget",
                field="budget_id",
            )
        lpo = await self._lpo_repo.get_by_id(data.lpo_id)
        if lpo is None:
            raise ResourceNotFoundException("LPO", data.lpo_id)
        if data.amount_minor > lpo.amount_minor:
            raise ValidationException(
                "Reservation amount cannot exceed LPO amount",
                field="amount_minor",
            )
        total_reserved_minor = await self._reservation_repo.sum_amount_by_budget_id(data.budget_id)
        currency = budget_entity.amount.currency
        current_reserved = Money(currency=currency, amount_minor=total_reserved_minor)
        additional = Money(currency=currency, amount_minor=data.amount_minor)
        budget_entity.validate_reservation(current_reserved, additional)
        return await self._reservation_repo.create(data)
