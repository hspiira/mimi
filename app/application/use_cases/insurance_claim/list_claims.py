"""List insurance claims use case."""

from app.application.dtos.insurance import InsuranceClaimResult
from app.application.interfaces.repositories import IInsuranceClaimRepository


class ListInsuranceClaimsUseCase:
    def __init__(self, repo: IInsuranceClaimRepository) -> None:
        self._repo = repo

    async def execute(
        self,
        insurance_policy_id: str | None = None,
        status: str | None = None,
    ) -> list[InsuranceClaimResult]:
        return await self._repo.list(
            insurance_policy_id=insurance_policy_id,
            status=status,
        )
