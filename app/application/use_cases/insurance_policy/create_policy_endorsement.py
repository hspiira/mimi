"""Create insurance policy endorsement use case."""

from app.application.dtos.insurance import (
    InsuranceEndorsementCreate,
    InsuranceEndorsementResult,
)
from app.application.interfaces.repositories import IInsurancePolicyRepository
from app.domain.exceptions import ResourceNotFoundException, ValidationException


class CreateInsurancePolicyEndorsementUseCase:
    def __init__(self, repo: IInsurancePolicyRepository) -> None:
        self._repo = repo

    async def execute(
        self, data: InsuranceEndorsementCreate
    ) -> InsuranceEndorsementResult:
        if not (data.endorsement_number and data.endorsement_number.strip()):
            raise ValidationException(
                "Endorsement number must be non-empty", field="endorsement_number"
            )
        policy = await self._repo.get_by_id(data.insurance_policy_id)
        if policy is None:
            raise ResourceNotFoundException(
                "Insurance policy", data.insurance_policy_id
            )
        return await self._repo.create_endorsement(data)
