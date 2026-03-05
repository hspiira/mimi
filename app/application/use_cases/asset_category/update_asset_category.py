"""Update asset category use case."""

from app.application.dtos.asset_category import (
    AssetCategoryResult,
    AssetCategoryUpdate,
)
from app.application.interfaces.repositories import IAssetCategoryRepository
from app.domain.exceptions import ValidationException


class UpdateAssetCategoryUseCase:
    """Updates an asset category by id. Only provided fields are updated."""

    def __init__(self, repo: IAssetCategoryRepository) -> None:
        self._repo = repo

    async def execute(
        self, id: str, data: AssetCategoryUpdate
    ) -> AssetCategoryResult | None:
        if data.code is not None and not data.code.strip():
            raise ValidationException(
                "Asset category code must be non-empty", field="code"
            )
        if data.name is not None and not data.name.strip():
            raise ValidationException(
                "Asset category name must be non-empty", field="name"
            )
        if data.asset_type is not None and not data.asset_type.strip():
            raise ValidationException(
                "Asset type must be non-empty", field="asset_type"
            )
        return await self._repo.update(id, data)
