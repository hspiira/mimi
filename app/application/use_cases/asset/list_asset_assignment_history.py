"""List asset assignment history use case."""

from app.application.dtos.asset import AssetAssignmentHistoryResult
from app.application.interfaces.repositories import IAssetRepository


class ListAssetAssignmentHistoryUseCase:
    """Lists assignment history for an asset."""

    def __init__(self, repo: IAssetRepository) -> None:
        self._repo = repo

    async def execute(self, asset_id: str) -> list[AssetAssignmentHistoryResult]:
        """Return assignment history entries for the asset, most recent first."""
        return await self._repo.list_assignment_history(asset_id)
