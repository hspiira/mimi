"""Create asset valuation history entry use case."""

from app.application.dtos.asset import (
    AssetValuationHistoryCreate,
    AssetValuationHistoryResult,
)
from app.application.interfaces.repositories import IAssetRepository
from app.domain.exceptions import ValidationException


class CreateAssetValuationHistoryUseCase:
    """Creates a valuation history entry for an asset."""

    def __init__(self, repo: IAssetRepository) -> None:
        self._repo = repo

    async def execute(
        self, data: AssetValuationHistoryCreate
    ) -> AssetValuationHistoryResult:
        if data.book_value_amount < 0:
            raise ValidationException(
                "book_value_amount must be >= 0", field="book_value_amount"
            )
        return await self._repo.create_valuation_history(data)
