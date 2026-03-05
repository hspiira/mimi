from app.application.dtos.purchase_order import (
    PurchaseOrderCreate,
    PurchaseOrderResult,
)
from app.application.interfaces.repositories import IPurchaseOrderRepository


class CreatePurchaseOrderUseCase:
    def __init__(self, repo: IPurchaseOrderRepository) -> None:
        self._repo = repo

    async def execute(self, data: PurchaseOrderCreate) -> PurchaseOrderResult:
        return await self._repo.create(data)
