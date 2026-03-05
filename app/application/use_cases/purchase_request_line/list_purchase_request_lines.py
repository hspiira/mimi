from app.application.dtos.purchase_request import PurchaseRequestLineResult
from app.application.interfaces.repositories import IPurchaseRequestLineRepository


class ListPurchaseRequestLinesUseCase:
    def __init__(self, repo: IPurchaseRequestLineRepository) -> None:
        self._repo = repo

    async def execute(self, purchase_request_id: str) -> list[PurchaseRequestLineResult]:
        return await self._repo.list_by_purchase_request_id(purchase_request_id)
