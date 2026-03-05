from app.application.dtos.purchase_order import (
    PurchaseOrderLineCreate,
    PurchaseOrderLineResult,
)
from app.application.interfaces.repositories import IPurchaseOrderRepository


class CreatePurchaseOrderLineUseCase:
    def __init__(self, repo: IPurchaseOrderRepository) -> None:
        self._repo = repo

    async def execute(
        self, purchase_order_id: str, data: PurchaseOrderLineCreate
    ) -> PurchaseOrderLineResult:
        return await self._repo.create_line(purchase_order_id, data)
