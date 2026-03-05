from app.application.dtos.purchase_order import PurchaseOrderLineResult
from app.application.interfaces.repositories import IPurchaseOrderRepository


class ListPurchaseOrderLinesUseCase:
    def __init__(self, repo: IPurchaseOrderRepository) -> None:
        self._repo = repo

    async def execute(self, purchase_order_id: str) -> list[PurchaseOrderLineResult]:
        return await self._repo.list_lines(purchase_order_id)
