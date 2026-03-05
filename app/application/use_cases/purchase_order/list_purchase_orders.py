from app.application.dtos.purchase_order import PurchaseOrderResult
from app.application.interfaces.repositories import IPurchaseOrderRepository


class ListPurchaseOrdersUseCase:
    def __init__(self, repo: IPurchaseOrderRepository) -> None:
        self._repo = repo

    async def execute(
        self,
        purchase_request_id: str | None = None,
        vendor_id: str | None = None,
    ) -> list[PurchaseOrderResult]:
        return await self._repo.list(
            purchase_request_id=purchase_request_id,
            vendor_id=vendor_id,
        )
