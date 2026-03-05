"""List budget consumptions by budget id use case."""

from app.application.dtos.budget import BudgetConsumptionResult
from app.application.interfaces.repositories import (
    IBudgetConsumptionRepository,
    IBudgetRepository,
)
from app.domain.exceptions import ResourceNotFoundException


class ListBudgetConsumptionsByBudgetUseCase:
    def __init__(
        self,
        consumption_repo: IBudgetConsumptionRepository,
        budget_repo: IBudgetRepository,
    ) -> None:
        self._consumption_repo = consumption_repo
        self._budget_repo = budget_repo

    async def execute(self, budget_id: str) -> list[BudgetConsumptionResult]:
        budget = await self._budget_repo.get_by_id(budget_id)
        if budget is None:
            raise ResourceNotFoundException("Budget", budget_id)
        return await self._consumption_repo.list_by_budget_id(budget_id)
