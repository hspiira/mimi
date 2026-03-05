from app.application.dtos.purchase_request import (
    PurchaseRequestLineCreate,
    PurchaseRequestLineResult,
)
from app.application.interfaces.repositories import IPurchaseRequestLineRepository


class CreatePurchaseRequestLineUseCase:
    def __init__(self, repo: IPurchaseRequestLineRepository) -> None:
        self._repo = repo

    async def execute(self, data: PurchaseRequestLineCreate) -> PurchaseRequestLineResult:
        return await self._repo.create(data)
