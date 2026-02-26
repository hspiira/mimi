"""List quotations by purchase request use case."""

from app.application.dtos.quotation import QuotationResult
from app.application.interfaces.repositories import IQuotationRepository


class ListQuotationsByPurchaseRequestUseCase:
    """Lists quotations for a given purchase request."""

    def __init__(self, repo: IQuotationRepository) -> None:
        self._repo = repo

    async def execute(self, purchase_request_id: str) -> list[QuotationResult]:
        """Return all quotations for the purchase request."""
        return await self._repo.list_by_purchase_request_id(purchase_request_id)
