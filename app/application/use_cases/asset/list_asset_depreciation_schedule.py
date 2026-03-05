"""List asset depreciation schedule use case."""

from app.application.dtos.asset import AssetDepreciationScheduleResult
from app.application.interfaces.repositories import IAssetRepository


class ListAssetDepreciationScheduleUseCase:
    """Lists depreciation schedule for an asset."""

    def __init__(self, repo: IAssetRepository) -> None:
        self._repo = repo

    async def execute(self, asset_id: str) -> list[AssetDepreciationScheduleResult]:
        """Return depreciation schedule for the asset, most recent period first."""
        return await self._repo.list_depreciation_schedule(asset_id)
