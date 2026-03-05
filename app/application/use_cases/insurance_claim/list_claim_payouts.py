"""List insurance claim payouts use case."""

from app.application.dtos.insurance import InsuranceClaimPayoutResult
from app.application.interfaces.repositories import IInsuranceClaimRepository
from app.domain.exceptions import ResourceNotFoundException


class ListInsuranceClaimPayoutsUseCase:
    def __init__(self, repo: IInsuranceClaimRepository) -> None:
        self._repo = repo

    async def execute(self, insurance_claim_id: str) -> list[InsuranceClaimPayoutResult]:
        claim = await self._repo.get_by_id(insurance_claim_id)
        if claim is None:
            raise ResourceNotFoundException("Insurance claim", insurance_claim_id)
        return await self._repo.list_payouts(insurance_claim_id)
