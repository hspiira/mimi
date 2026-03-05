"""Create claim use case."""

from app.application.dtos.claim import ClaimCreate, ClaimResult
from app.application.interfaces.repositories import IClaimRepository, ILpoRepository
from app.domain.exceptions import ResourceNotFoundException


class CreateClaimUseCase:
    """Creates a claim linked to an LPO (e.g. insurance claim reference)."""

    def __init__(
        self,
        claim_repo: IClaimRepository,
        lpo_repo: ILpoRepository,
    ) -> None:
        self._claim_repo = claim_repo
        self._lpo_repo = lpo_repo

    async def execute(self, data: ClaimCreate) -> ClaimResult:
        """Create claim. LPO must exist."""
        lpo = await self._lpo_repo.get_by_id(data.lpo_id)
        if lpo is None:
            raise ResourceNotFoundException("LPO", data.lpo_id)
        return await self._claim_repo.create(data)
