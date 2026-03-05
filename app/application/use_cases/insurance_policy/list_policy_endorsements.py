"""List insurance policy endorsements use case."""

from app.application.dtos.insurance import InsuranceEndorsementResult
from app.application.interfaces.repositories import IInsurancePolicyRepository
from app.domain.exceptions import ResourceNotFoundException


class ListInsurancePolicyEndorsementsUseCase:
    def __init__(self, repo: IInsurancePolicyRepository) -> None:
        self._repo = repo

    async def execute(
        self, insurance_policy_id: str
    ) -> list[InsuranceEndorsementResult]:
        policy = await self._repo.get_by_id(insurance_policy_id)
        if policy is None:
            raise ResourceNotFoundException("Insurance policy", insurance_policy_id)
        return await self._repo.list_endorsements(insurance_policy_id)
