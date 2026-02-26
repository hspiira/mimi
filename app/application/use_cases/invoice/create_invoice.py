"""Create invoice use case. Enforces invoice amount <= delivered value for LPO."""

from app.application.dtos.invoice import InvoiceCreate, InvoiceResult
from app.application.interfaces.repositories import (
    IDeliveryNoteRepository,
    IInvoiceRepository,
    ILpoRepository,
)
from app.domain.exceptions import ResourceNotFoundException, ValidationException


class CreateInvoiceUseCase:
    """Creates an invoice. Total invoiced for LPO cannot exceed total delivered."""

    def __init__(
        self,
        invoice_repo: IInvoiceRepository,
        delivery_repo: IDeliveryNoteRepository,
        lpo_repo: ILpoRepository,
    ) -> None:
        self._invoice_repo = invoice_repo
        self._delivery_repo = delivery_repo
        self._lpo_repo = lpo_repo

    async def execute(self, data: InvoiceCreate) -> InvoiceResult:
        """Create invoice if total invoiced + amount <= total delivered for LPO."""
        if data.amount_minor <= 0:
            raise ValidationException(
                "Invoice amount must be positive",
                field="amount_minor",
            )
        lpo = await self._lpo_repo.get_by_id(data.lpo_id)
        if lpo is None:
            raise ResourceNotFoundException("LPO", data.lpo_id)
        if data.currency != lpo.currency:
            raise ValidationException(
                "Invoice currency must match LPO currency",
                field="currency",
            )
        total_delivered = await self._delivery_repo.sum_amount_by_lpo_id(data.lpo_id)
        total_invoiced = await self._invoice_repo.sum_amount_by_lpo_id(data.lpo_id)
        if total_invoiced + data.amount_minor > total_delivered:
            raise ValidationException(
                "Total invoiced amount cannot exceed total delivered value for this LPO",
                field="amount_minor",
            )
        return await self._invoice_repo.create(data)
