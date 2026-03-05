"""Create quotation use case."""

from app.application.dtos.quotation import QuotationCreate, QuotationResult
from app.application.interfaces.repositories import IQuotationRepository


class CreateQuotationUseCase:
    """Creates a quotation for a purchase request (status PENDING)."""

    def __init__(self, repo: IQuotationRepository) -> None:
        self._repo = repo

    async def execute(self, data: QuotationCreate) -> QuotationResult:
        """Create quotation and return result."""
        return await self._repo.create(data)
