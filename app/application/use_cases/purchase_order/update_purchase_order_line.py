from app.application.dtos.purchase_order import (
    PurchaseOrderLineResult,
    PurchaseOrderLineUpdate,
)
from app.application.interfaces.repositories import IPurchaseOrderRepository


class UpdatePurchaseOrderLineUseCase:
    def __init__(self, repo: IPurchaseOrderRepository) -> None:
        self._repo = repo

    async def execute(
        self, line_id: str, data: PurchaseOrderLineUpdate
    ) -> PurchaseOrderLineResult | None:
        return await self._repo.update_line(line_id, data)
