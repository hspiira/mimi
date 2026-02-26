"""List invoices by LPO use case."""

from app.application.dtos.invoice import InvoiceResult
from app.application.interfaces.repositories import IInvoiceRepository


class ListInvoicesByLpoUseCase:
    """Lists invoices for an LPO."""

    def __init__(self, repo: IInvoiceRepository) -> None:
        self._repo = repo

    async def execute(self, lpo_id: str) -> list[InvoiceResult]:
        """Return all invoices for the LPO."""
        return await self._repo.list_by_lpo_id(lpo_id)
