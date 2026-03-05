"""List insurance policies use case."""

from app.application.dtos.insurance import InsurancePolicyResult
from app.application.interfaces.repositories import IInsurancePolicyRepository


class ListInsurancePoliciesUseCase:
    def __init__(self, repo: IInsurancePolicyRepository) -> None:
        self._repo = repo

    async def execute(
        self,
        insurer_vendor_id: str | None = None,
        status: str | None = None,
    ) -> list[InsurancePolicyResult]:
        return await self._repo.list(
            insurer_vendor_id=insurer_vendor_id,
            status=status,
        )
