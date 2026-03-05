from app.application.dtos.purchase_request import ApprovalResult
from app.application.interfaces.repositories import IApprovalRepository


class ListApprovalsUseCase:
    def __init__(self, repo: IApprovalRepository) -> None:
        self._repo = repo

    async def execute(
        self, approvable_type: str, approvable_id: str
    ) -> list[ApprovalResult]:
        return await self._repo.list_by_approvable(approvable_type, approvable_id)
