"""Create payment use case. Enforces payment amount <= invoice amount."""

from app.application.dtos.payment import PaymentCreate, PaymentResult
from app.application.interfaces.repositories import IInvoiceRepository, IPaymentRepository
from app.domain.exceptions import ResourceNotFoundException, ValidationException


class CreatePaymentUseCase:
    """Creates a payment. Total paid for invoice cannot exceed invoice amount."""

    def __init__(
        self,
        payment_repo: IPaymentRepository,
        invoice_repo: IInvoiceRepository,
    ) -> None:
        self._payment_repo = payment_repo
        self._invoice_repo = invoice_repo

    async def execute(self, data: PaymentCreate) -> PaymentResult:
        """Create payment if total paid + amount <= invoice amount."""
        if data.amount_minor <= 0:
            raise ValidationException(
                "Payment amount must be positive",
                field="amount_minor",
            )
        invoice = await self._invoice_repo.get_by_id(data.invoice_id)
        if invoice is None:
            raise ResourceNotFoundException("Invoice", data.invoice_id)
        if data.currency != invoice.currency:
            raise ValidationException(
                "Payment currency must match invoice currency",
                field="currency",
            )
        total_paid = await self._payment_repo.sum_amount_by_invoice_id(data.invoice_id)
        if total_paid + data.amount_minor > invoice.amount_minor:
            raise ValidationException(
                "Total payments cannot exceed invoice amount",
                field="amount_minor",
            )
        return await self._payment_repo.create(data)
