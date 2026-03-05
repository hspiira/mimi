from app.application.dtos.procurement_invoice import (
    ProcurementInvoiceCreate,
    ProcurementInvoiceResult,
)
from app.application.interfaces.repositories import IProcurementInvoiceRepository


class CreateProcurementInvoiceUseCase:
    def __init__(self, repo: IProcurementInvoiceRepository) -> None:
        self._repo = repo

    async def execute(self, data: ProcurementInvoiceCreate) -> ProcurementInvoiceResult:
        return await self._repo.create(data)
