"""Create insurance claim use case."""

from app.application.dtos.insurance import InsuranceClaimCreate, InsuranceClaimResult
from app.application.interfaces.repositories import IInsuranceClaimRepository
from app.domain.exceptions import ValidationException


class CreateInsuranceClaimUseCase:
    def __init__(self, repo: IInsuranceClaimRepository) -> None:
        self._repo = repo

    async def execute(self, data: InsuranceClaimCreate) -> InsuranceClaimResult:
        if not (data.claim_number and data.claim_number.strip()):
            raise ValidationException(
                "Claim number must be non-empty", field="claim_number"
            )
        if not data.insurance_policy_id:
            raise ValidationException(
                "Insurance policy is required", field="insurance_policy_id"
            )
        if not (data.claim_type and data.claim_type.strip()):
            raise ValidationException(
                "Claim type must be non-empty", field="claim_type"
            )
        return await self._repo.create(data)
