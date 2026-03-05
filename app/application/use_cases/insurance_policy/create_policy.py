"""Create insurance policy use case."""

from app.application.dtos.insurance import InsurancePolicyCreate, InsurancePolicyResult
from app.application.interfaces.repositories import IInsurancePolicyRepository
from app.domain.exceptions import ValidationException


class CreateInsurancePolicyUseCase:
    def __init__(self, repo: IInsurancePolicyRepository) -> None:
        self._repo = repo

    async def execute(self, data: InsurancePolicyCreate) -> InsurancePolicyResult:
        if not (data.policy_number and data.policy_number.strip()):
            raise ValidationException(
                "Policy number must be non-empty", field="policy_number"
            )
        if not data.insurer_vendor_id:
            raise ValidationException(
                "Insurer vendor is required", field="insurer_vendor_id"
            )
        if not (data.policy_type and data.policy_type.strip()):
            raise ValidationException(
                "Policy type must be non-empty", field="policy_type"
            )
        if data.start_date > data.end_date:
            raise ValidationException(
                "Start date must be before or equal to end date",
                field="start_date",
            )
        return await self._repo.create(data)
