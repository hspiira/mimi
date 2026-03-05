from app.application.dtos.procurement_invoice import (
    ProcurementPaymentCreate,
    ProcurementPaymentResult,
    ProcurementInvoiceUpdate,
)
from app.application.interfaces.repositories import (
    IProcurementInvoiceRepository,
    IProcurementPaymentRepository,
)
from app.domain.exceptions import ValidationException


class CreateProcurementPaymentUseCase:
    def __init__(
        self,
        payment_repo: IProcurementPaymentRepository,
        invoice_repo: IProcurementInvoiceRepository,
    ) -> None:
        self._payment_repo = payment_repo
        self._invoice_repo = invoice_repo

    async def execute(self, data: ProcurementPaymentCreate) -> ProcurementPaymentResult:
        invoice = await self._invoice_repo.get_by_id(data.procurement_invoice_id)
        if invoice is None:
            raise ValidationException(
                f"Invoice not found: {data.procurement_invoice_id}",
                field="procurement_invoice_id",
            )
        payments = await self._payment_repo.list_by_invoice_id(
            data.procurement_invoice_id
        )
        total_paid = sum(p.amount for p in payments)
        if total_paid + data.amount > invoice.total_amount:
            raise ValidationException(
                "Sum of payments would exceed invoice total_amount",
                field="amount",
            )
        payment = await self._payment_repo.create(data)
        new_paid = invoice.paid_amount + data.amount
        await self._invoice_repo.update(
            data.procurement_invoice_id,
            ProcurementInvoiceUpdate(paid_amount=new_paid),
        )
        return payment
