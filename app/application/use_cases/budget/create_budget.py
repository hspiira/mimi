"""Create budget use case."""

from app.application.dtos.budget import BudgetCreate, BudgetResult
from app.application.interfaces.repositories import IBudgetRepository
from app.domain.exceptions import ValidationException


class CreateBudgetUseCase:
    """Creates a budget pool (status ACTIVE)."""

    def __init__(self, repo: IBudgetRepository) -> None:
        self._repo = repo

    async def execute(self, data: BudgetCreate) -> BudgetResult:
        """Create budget. Amount must be non-negative."""
        if data.amount_minor < 0:
            raise ValidationException(
                "Budget amount must be non-negative",
                field="amount_minor",
            )
        return await self._repo.create(data)
