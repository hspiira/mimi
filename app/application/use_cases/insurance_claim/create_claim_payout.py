"""Create insurance claim payout use case."""

from app.application.dtos.insurance import (
    InsuranceClaimPayoutCreate,
    InsuranceClaimPayoutResult,
)
from app.application.interfaces.repositories import IInsuranceClaimRepository
from app.domain.exceptions import ResourceNotFoundException, ValidationException


class CreateInsuranceClaimPayoutUseCase:
    def __init__(self, repo: IInsuranceClaimRepository) -> None:
        self._repo = repo

    async def execute(
        self, data: InsuranceClaimPayoutCreate
    ) -> InsuranceClaimPayoutResult:
        if not (data.currency and data.currency.strip()):
            raise ValidationException(
                "Currency must be non-empty", field="currency"
            )
        if data.amount <= 0:
            raise ValidationException(
                "Amount must be positive", field="amount"
            )
        try:
            return await self._repo.create_payout(data)
        except ValueError as e:
            raise ValidationException(str(e))
