from app.application.dtos.procurement_invoice import (
    ProcurementInvoiceResult,
    ProcurementInvoiceUpdate,
)
from app.application.interfaces.repositories import IProcurementInvoiceRepository
from app.domain.exceptions import ValidationException


class UpdateProcurementInvoiceUseCase:
    def __init__(self, repo: IProcurementInvoiceRepository) -> None:
        self._repo = repo

    async def execute(
        self, invoice_id: str, data: ProcurementInvoiceUpdate
    ) -> ProcurementInvoiceResult | None:
        if data.paid_amount is not None:
            existing = await self._repo.get_by_id(invoice_id)
            if existing and data.paid_amount > existing.total_amount:
                raise ValidationException(
                    "paid_amount cannot exceed total_amount",
                    field="paid_amount",
                )
        return await self._repo.update(invoice_id, data)
