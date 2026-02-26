"""Create budget reservation use case. Enforces reservation <= budget and <= LPO."""

from app.application.dtos.budget import BudgetReservationCreate, BudgetReservationResult
from app.application.interfaces.repositories import (
    IBudgetRepository,
    IBudgetReservationRepository,
    ILpoRepository,
)
from app.domain.enums import BudgetStatus
from app.domain.exceptions import ResourceNotFoundException, ValidationException


class CreateBudgetReservationUseCase:
    """Creates a budget reservation (links budget to LPO). Total reserved <= budget; amount <= LPO."""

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
        """Create reservation if total reserved + amount <= budget.amount and amount <= LPO.amount."""
        if data.amount_minor <= 0:
            raise ValidationException(
                "Reservation amount must be positive",
                field="amount_minor",
            )
        budget = await self._budget_repo.get_by_id(data.budget_id)
        if budget is None:
            raise ResourceNotFoundException("Budget", data.budget_id)
        if budget.status != BudgetStatus.ACTIVE:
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
        total_reserved = await self._reservation_repo.sum_amount_by_budget_id(data.budget_id)
        if total_reserved + data.amount_minor > budget.amount_minor:
            raise ValidationException(
                "Total reservations cannot exceed budget amount",
                field="amount_minor",
            )
        return await self._reservation_repo.create(data)
