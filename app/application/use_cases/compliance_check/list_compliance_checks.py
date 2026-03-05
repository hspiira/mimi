"""List compliance checks use case."""

from app.application.dtos.compliance_check import ComplianceCheckResult
from app.application.interfaces.repositories import IComplianceCheckRepository


class ListComplianceChecksUseCase:
    def __init__(self, repo: IComplianceCheckRepository) -> None:
        self._repo = repo

    async def execute(
        self,
        entity_type: str | None = None,
        entity_id: str | None = None,
    ) -> list[ComplianceCheckResult]:
        return await self._repo.list(
            entity_type=entity_type,
            entity_id=entity_id,
        )
