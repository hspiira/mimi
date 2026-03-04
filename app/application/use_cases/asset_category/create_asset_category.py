"""Create asset category use case."""

from app.application.dtos.asset_category import (
    AssetCategoryCreate,
    AssetCategoryResult,
)
from app.application.interfaces.repositories import IAssetCategoryRepository
from app.domain.exceptions import ValidationException


class CreateAssetCategoryUseCase:
    """Creates an asset category. Code, name and asset_type required."""

    def __init__(self, repo: IAssetCategoryRepository) -> None:
        self._repo = repo

    async def execute(self, data: AssetCategoryCreate) -> AssetCategoryResult:
        if not (data.code and data.code.strip()):
            raise ValidationException(
                "Asset category code must be non-empty", field="code"
            )
        if not (data.name and data.name.strip()):
            raise ValidationException(
                "Asset category name must be non-empty", field="name"
            )
        if not (data.asset_type and data.asset_type.strip()):
            raise ValidationException(
                "Asset type must be non-empty", field="asset_type"
            )
        return await self._repo.create(data)
