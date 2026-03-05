"""List asset valuation history use case."""

from app.application.dtos.asset import AssetValuationHistoryResult
from app.application.interfaces.repositories import IAssetRepository


class ListAssetValuationHistoryUseCase:
    """Lists valuation history for an asset."""

    def __init__(self, repo: IAssetRepository) -> None:
        self._repo = repo

    async def execute(self, asset_id: str) -> list[AssetValuationHistoryResult]:
        """Return valuation history for the asset, most recent first."""
        return await self._repo.list_valuation_history(asset_id)
