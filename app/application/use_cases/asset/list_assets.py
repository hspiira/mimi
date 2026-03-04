"""List assets use case."""

from app.application.dtos.asset import AssetResult
from app.application.interfaces.repositories import IAssetRepository


class ListAssetsUseCase:
    """Lists assets via the repository."""

    def __init__(self, repo: IAssetRepository) -> None:
        self._repo = repo

    async def execute(
        self, include_soft_deleted: bool = False
    ) -> list[AssetResult]:
        """Return all assets. Optionally include soft-deleted."""
        return await self._repo.list(include_soft_deleted=include_soft_deleted)
