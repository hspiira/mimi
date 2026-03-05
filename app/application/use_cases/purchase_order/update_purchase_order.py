from app.application.dtos.purchase_order import (
    PurchaseOrderResult,
    PurchaseOrderUpdate,
)
from app.application.interfaces.repositories import IPurchaseOrderRepository


class UpdatePurchaseOrderUseCase:
    def __init__(self, repo: IPurchaseOrderRepository) -> None:
        self._repo = repo

    async def execute(
        self, purchase_order_id: str, data: PurchaseOrderUpdate
    ) -> PurchaseOrderResult | None:
        return await self._repo.update(purchase_order_id, data)
