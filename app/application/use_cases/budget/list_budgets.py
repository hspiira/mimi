"""List budgets use case."""

from app.application.dtos.budget import BudgetResult
from app.application.interfaces.repositories import IBudgetRepository


class ListBudgetsUseCase:
    """Lists all budgets."""

    def __init__(self, repo: IBudgetRepository) -> None:
        self._repo = repo

    async def execute(self) -> list[BudgetResult]:
        """Return all budgets."""
        return await self._repo.list()
