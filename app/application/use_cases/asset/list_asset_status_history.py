"""List asset status history use case."""

from app.application.dtos.asset import AssetStatusHistoryResult
from app.application.interfaces.repositories import IAssetRepository


class ListAssetStatusHistoryUseCase:
    """Lists status history for an asset."""

    def __init__(self, repo: IAssetRepository) -> None:
        self._repo = repo

    async def execute(self, asset_id: str) -> list[AssetStatusHistoryResult]:
        """Return status history entries for the asset, most recent first."""
        return await self._repo.list_status_history(asset_id)
