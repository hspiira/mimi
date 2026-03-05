"""Get insurance claim by id use case."""

from app.application.dtos.insurance import InsuranceClaimResult
from app.application.interfaces.repositories import IInsuranceClaimRepository
from app.domain.exceptions import ResourceNotFoundException


class GetInsuranceClaimUseCase:
    def __init__(self, repo: IInsuranceClaimRepository) -> None:
        self._repo = repo

    async def execute(self, id: str) -> InsuranceClaimResult:
        claim = await self._repo.get_by_id(id)
        if claim is None:
            raise ResourceNotFoundException("Insurance claim", id)
        return claim
