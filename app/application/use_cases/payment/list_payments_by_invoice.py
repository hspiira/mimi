"""List payments by invoice use case."""

from app.application.dtos.payment import PaymentResult
from app.application.interfaces.repositories import IPaymentRepository


class ListPaymentsByInvoiceUseCase:
    """Lists payments for an invoice."""

    def __init__(self, repo: IPaymentRepository) -> None:
        self._repo = repo

    async def execute(self, invoice_id: str) -> list[PaymentResult]:
        """Return all payments for the invoice."""
        return await self._repo.list_by_invoice_id(invoice_id)
