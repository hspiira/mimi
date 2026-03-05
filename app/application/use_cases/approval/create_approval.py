from app.application.dtos.purchase_request import ApprovalCreate, ApprovalResult
from app.application.interfaces.repositories import IApprovalRepository


class CreateApprovalUseCase:
    def __init__(self, repo: IApprovalRepository) -> None:
        self._repo = repo

    async def execute(self, data: ApprovalCreate) -> ApprovalResult:
        return await self._repo.create(data)
