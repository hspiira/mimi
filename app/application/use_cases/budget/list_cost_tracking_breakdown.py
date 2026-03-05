"""List cost tracking breakdown by asset or purchase order line use case."""

from app.application.dtos.budget import CostTrackingBreakdownResult
from app.application.interfaces.repositories import (
    ICostTrackingBreakdownRepository,
)
from app.domain.exceptions import ValidationException


class ListCostTrackingBreakdownUseCase:
    def __init__(
        self,
        repo: ICostTrackingBreakdownRepository,
    ) -> None:
        self._repo = repo

    async def execute(
        self,
        asset_id: str | None = None,
        purchase_order_line_id: str | None = None,
    ) -> list[CostTrackingBreakdownResult]:
        if asset_id and purchase_order_line_id:
            raise ValidationException(
                "Provide either asset_id or purchase_order_line_id, not both"
            )
        if asset_id:
            return await self._repo.list_by_asset_id(asset_id)
        if purchase_order_line_id:
            return await self._repo.list_by_purchase_order_line_id(
                purchase_order_line_id
            )
        raise ValidationException(
            "Provide either asset_id or purchase_order_line_id"
        )
