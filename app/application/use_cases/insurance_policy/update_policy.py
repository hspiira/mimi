"""Update insurance policy use case."""

from app.application.dtos.insurance import (
    InsurancePolicyResult,
    InsurancePolicyUpdate,
)
from app.application.interfaces.repositories import IInsurancePolicyRepository
from app.domain.exceptions import ResourceNotFoundException


class UpdateInsurancePolicyUseCase:
    def __init__(self, repo: IInsurancePolicyRepository) -> None:
        self._repo = repo

    async def execute(self, id: str, data: InsurancePolicyUpdate) -> InsurancePolicyResult:
        updated = await self._repo.update(id, data)
        if updated is None:
            raise ResourceNotFoundException("Insurance policy", id)
        return updated
