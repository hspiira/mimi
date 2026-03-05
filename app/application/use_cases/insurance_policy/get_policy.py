"""Get insurance policy by id use case."""

from app.application.dtos.insurance import InsurancePolicyResult
from app.application.interfaces.repositories import IInsurancePolicyRepository
from app.domain.exceptions import ResourceNotFoundException


class GetInsurancePolicyUseCase:
    def __init__(self, repo: IInsurancePolicyRepository) -> None:
        self._repo = repo

    async def execute(self, id: str) -> InsurancePolicyResult:
        policy = await self._repo.get_by_id(id)
        if policy is None:
            raise ResourceNotFoundException("Insurance policy", id)
        return policy
