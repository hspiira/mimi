"""Create payment use case. Enforces payment amount <= invoice via domain entity."""

from app.application.dtos.payment import PaymentCreate, PaymentResult
from app.application.interfaces.repositories import IInvoiceRepository, IPaymentRepository
from app.domain.exceptions import ResourceNotFoundException, ValidationException
from app.domain.value_objects import Money


class CreatePaymentUseCase:
    """Creates a payment. Uses Invoice.validate_payment_total for invariant."""

    def __init__(
        self,
        payment_repo: IPaymentRepository,
        invoice_repo: IInvoiceRepository,
    ) -> None:
        self._payment_repo = payment_repo
        self._invoice_repo = invoice_repo

    async def execute(self, data: PaymentCreate) -> PaymentResult:
        """Create payment if total paid + amount <= invoice amount (entity validation)."""
        if data.amount_minor <= 0:
            raise ValidationException(
                "Payment amount must be positive",
                field="amount_minor",
            )
        invoice_entity = await self._invoice_repo.get_entity_by_id(data.invoice_id)
        if invoice_entity is None:
            raise ResourceNotFoundException("Invoice", data.invoice_id)
        total_paid_minor = await self._payment_repo.sum_amount_by_invoice_id(data.invoice_id)
        current_paid = Money(currency=data.currency, amount_minor=total_paid_minor)
        additional = Money(currency=data.currency, amount_minor=data.amount_minor)
        invoice_entity.validate_payment_total(current_paid, additional)
        return await self._payment_repo.create(data)
