"""List budget reservations by budget use case."""

from app.application.dtos.budget import BudgetReservationResult
from app.application.interfaces.repositories import IBudgetReservationRepository


class ListBudgetReservationsByBudgetUseCase:
    """Lists reservations for a budget."""

    def __init__(self, repo: IBudgetReservationRepository) -> None:
        self._repo = repo

    async def execute(self, budget_id: str) -> list[BudgetReservationResult]:
        """Return all reservations for the budget."""
        return await self._repo.list_by_budget_id(budget_id)
