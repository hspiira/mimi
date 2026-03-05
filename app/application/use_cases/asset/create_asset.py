"""Create asset use case."""

from app.application.dtos.asset import AssetCreate, AssetResult
from app.application.interfaces.repositories import IAssetRepository
from app.domain.exceptions import ValidationException


class CreateAssetUseCase:
    """Creates an asset. Asset number, category_id and name required."""

    def __init__(self, repo: IAssetRepository) -> None:
        self._repo = repo

    async def execute(self, data: AssetCreate) -> AssetResult:
        if not (data.asset_number and data.asset_number.strip()):
            raise ValidationException(
                "Asset number must be non-empty", field="asset_number"
            )
        if not (data.category_id and data.category_id.strip()):
            raise ValidationException(
                "Category is required", field="category_id"
            )
        if not (data.name and data.name.strip()):
            raise ValidationException("Asset name must be non-empty", field="name")
        return await self._repo.create(data)
