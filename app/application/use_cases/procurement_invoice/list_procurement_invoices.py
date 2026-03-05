from app.application.dtos.procurement_invoice import ProcurementInvoiceResult
from app.application.interfaces.repositories import IProcurementInvoiceRepository


class ListProcurementInvoicesUseCase:
    def __init__(self, repo: IProcurementInvoiceRepository) -> None:
        self._repo = repo

    async def execute(
        self, purchase_order_id: str
    ) -> list[ProcurementInvoiceResult]:
        return await self._repo.list_by_purchase_order_id(purchase_order_id)
