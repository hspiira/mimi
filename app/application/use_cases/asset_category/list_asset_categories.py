"""List asset categories use case."""

from app.application.dtos.asset_category import AssetCategoryResult
from app.application.interfaces.repositories import IAssetCategoryRepository


class ListAssetCategoriesUseCase:
    """Lists asset categories via the repository."""

    def __init__(self, repo: IAssetCategoryRepository) -> None:
        self._repo = repo

    async def execute(self) -> list[AssetCategoryResult]:
        """Return all asset categories."""
        return await self._repo.list()
