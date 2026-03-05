"""Create insurance policy asset use case."""

from app.application.dtos.insurance import (
    InsurancePolicyAssetCreate,
    InsurancePolicyAssetResult,
)
from app.application.interfaces.repositories import IInsurancePolicyRepository
from app.domain.exceptions import ResourceNotFoundException


class CreateInsurancePolicyAssetUseCase:
    def __init__(self, repo: IInsurancePolicyRepository) -> None:
        self._repo = repo

    async def execute(
        self, data: InsurancePolicyAssetCreate
    ) -> InsurancePolicyAssetResult:
        policy = await self._repo.get_by_id(data.insurance_policy_id)
        if policy is None:
            raise ResourceNotFoundException(
                "Insurance policy", data.insurance_policy_id
            )
        return await self._repo.create_asset(data)
