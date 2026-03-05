"""List claims by LPO use case."""

from app.application.dtos.claim import ClaimResult
from app.application.interfaces.repositories import IClaimRepository


class ListClaimsByLpoUseCase:
    """Lists claims for an LPO."""

    def __init__(self, repo: IClaimRepository) -> None:
        self._repo = repo

    async def execute(self, lpo_id: str) -> list[ClaimResult]:
        """Return all claims for the LPO."""
        return await self._repo.list_by_lpo_id(lpo_id)
