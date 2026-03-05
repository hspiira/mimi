"""Create compliance check use case."""

from app.application.dtos.compliance_check import (
    ComplianceCheckCreate,
    ComplianceCheckResult,
)
from app.application.interfaces.repositories import IComplianceCheckRepository
from app.domain.exceptions import ValidationException


class CreateComplianceCheckUseCase:
    def __init__(self, repo: IComplianceCheckRepository) -> None:
        self._repo = repo

    async def execute(
        self, data: ComplianceCheckCreate
    ) -> ComplianceCheckResult:
        if not (data.check_type and data.check_type.strip()):
            raise ValidationException(
                "Check type must be non-empty", field="check_type"
            )
        if not (data.check_name and data.check_name.strip()):
            raise ValidationException(
                "Check name must be non-empty", field="check_name"
            )
        if data.result not in ("PASS", "FAIL", "WARNING", "N/A"):
            raise ValidationException(
                "Result must be one of PASS, FAIL, WARNING, N/A",
                field="result",
            )
        return await self._repo.create(data)
