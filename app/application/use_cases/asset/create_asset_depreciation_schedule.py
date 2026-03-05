"""Create asset depreciation schedule row use case."""

from app.application.dtos.asset import (
    AssetDepreciationScheduleCreate,
    AssetDepreciationScheduleResult,
)
from app.application.interfaces.repositories import IAssetRepository
from app.domain.exceptions import ValidationException


class CreateAssetDepreciationScheduleUseCase:
    """Creates a depreciation schedule row for an asset."""

    def __init__(self, repo: IAssetRepository) -> None:
        self._repo = repo

    async def execute(
        self, data: AssetDepreciationScheduleCreate
    ) -> AssetDepreciationScheduleResult:
        if data.period_end < data.period_start:
            raise ValidationException(
                "period_end must be >= period_start", field="period_end"
            )
        if data.closing_book_value != data.opening_book_value - data.depreciation_amount:
            raise ValidationException(
                "closing_book_value must equal opening_book_value - depreciation_amount",
                field="closing_book_value",
            )
        return await self._repo.create_depreciation_schedule(data)
