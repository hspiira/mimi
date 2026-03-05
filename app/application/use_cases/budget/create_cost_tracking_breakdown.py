"""Create cost tracking breakdown use case."""

from app.application.dtos.budget import (
    CostTrackingBreakdownCreate,
    CostTrackingBreakdownResult,
)
from app.application.interfaces.repositories import (
    ICostTrackingBreakdownRepository,
)
from app.domain.exceptions import ValidationException


class CreateCostTrackingBreakdownUseCase:
    def __init__(self, repo: ICostTrackingBreakdownRepository) -> None:
        self._repo = repo

    async def execute(
        self, data: CostTrackingBreakdownCreate
    ) -> CostTrackingBreakdownResult:
        if not (data.cost_type and data.cost_type.strip()):
            raise ValidationException(
                "Cost type must be non-empty", field="cost_type"
            )
        if not (data.currency and data.currency.strip()):
            raise ValidationException(
                "Currency must be non-empty", field="currency"
            )
        if data.amount <= 0:
            raise ValidationException("Amount must be positive", field="amount")
        if not data.asset_id and not data.purchase_order_line_id:
            raise ValidationException(
                "Either asset_id or purchase_order_line_id is required"
            )
        if data.asset_id and data.purchase_order_line_id:
            raise ValidationException(
                "Provide either asset_id or purchase_order_line_id, not both"
            )
        return await self._repo.create(data)
