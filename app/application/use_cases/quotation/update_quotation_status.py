"""Update quotation status use case (accept/reject)."""

from app.application.dtos.quotation import QuotationResult
from app.application.interfaces.repositories import IQuotationRepository
from app.domain.enums import QuotationStatus


class UpdateQuotationStatusUseCase:
    """Updates quotation status (e.g. accept or reject)."""

    def __init__(self, repo: IQuotationRepository) -> None:
        self._repo = repo

    async def execute(
        self,
        id: str,
        new_status: QuotationStatus,
    ) -> QuotationResult | None:
        """Update status; return result or None if not found."""
        return await self._repo.update_status(id, new_status)
