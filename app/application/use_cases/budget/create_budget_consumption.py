"""Create budget consumption use case."""

from app.application.dtos.budget import (
    BudgetConsumptionCreate,
    BudgetConsumptionResult,
)
from app.application.interfaces.repositories import (
    IBudgetConsumptionRepository,
    IBudgetRepository,
)
from app.domain.exceptions import ResourceNotFoundException, ValidationException


class CreateBudgetConsumptionUseCase:
    def __init__(
        self,
        consumption_repo: IBudgetConsumptionRepository,
        budget_repo: IBudgetRepository,
    ) -> None:
        self._consumption_repo = consumption_repo
        self._budget_repo = budget_repo

    async def execute(
        self, data: BudgetConsumptionCreate
    ) -> BudgetConsumptionResult:
        if not (data.consumable_type and data.consumable_type.strip()):
            raise ValidationException(
                "Consumable type must be non-empty", field="consumable_type"
            )
        if not data.consumable_id:
            raise ValidationException(
                "Consumable id is required", field="consumable_id"
            )
        if not (data.currency and data.currency.strip()):
            raise ValidationException(
                "Currency must be non-empty", field="currency"
            )
        if data.amount <= 0:
            raise ValidationException("Amount must be positive", field="amount")
        budget = await self._budget_repo.get_by_id(data.budget_id)
        if budget is None:
            raise ResourceNotFoundException("Budget", data.budget_id)
        return await self._consumption_repo.create(data)
