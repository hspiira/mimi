"""Update asset use case."""

from app.application.dtos.asset import AssetResult, AssetUpdate
from app.application.interfaces.repositories import IAssetRepository
from app.domain.exceptions import ValidationException


class UpdateAssetUseCase:
    """Updates an asset by id. Only provided fields are updated."""

    def __init__(self, repo: IAssetRepository) -> None:
        self._repo = repo

    async def execute(self, id: str, data: AssetUpdate) -> AssetResult | None:
        if data.asset_number is not None and not data.asset_number.strip():
            raise ValidationException(
                "Asset number must be non-empty", field="asset_number"
            )
        if data.category_id is not None and not data.category_id.strip():
            raise ValidationException(
                "Category is required", field="category_id"
            )
        if data.name is not None and not data.name.strip():
            raise ValidationException(
                "Asset name must be non-empty", field="name"
            )
        return await self._repo.update(id, data)
