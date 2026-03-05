from app.application.dtos.procurement_invoice import ProcurementPaymentResult
from app.application.interfaces.repositories import IProcurementPaymentRepository


class ListProcurementPaymentsUseCase:
    def __init__(self, repo: IProcurementPaymentRepository) -> None:
        self._repo = repo

    async def execute(
        self, procurement_invoice_id: str
    ) -> list[ProcurementPaymentResult]:
        return await self._repo.list_by_invoice_id(procurement_invoice_id)
