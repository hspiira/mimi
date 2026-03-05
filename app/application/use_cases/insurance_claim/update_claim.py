"""Update insurance claim use case."""

from app.application.dtos.insurance import (
    InsuranceClaimResult,
    InsuranceClaimUpdate,
)
from app.application.interfaces.repositories import IInsuranceClaimRepository
from app.domain.exceptions import ResourceNotFoundException


class UpdateInsuranceClaimUseCase:
    def __init__(self, repo: IInsuranceClaimRepository) -> None:
        self._repo = repo

    async def execute(self, id: str, data: InsuranceClaimUpdate) -> InsuranceClaimResult:
        updated = await self._repo.update(id, data)
        if updated is None:
            raise ResourceNotFoundException("Insurance claim", id)
        return updated
