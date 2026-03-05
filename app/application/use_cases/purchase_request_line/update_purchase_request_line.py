from app.application.dtos.purchase_request import (
    PurchaseRequestLineResult,
    PurchaseRequestLineUpdate,
)
from app.application.interfaces.repositories import IPurchaseRequestLineRepository


class UpdatePurchaseRequestLineUseCase:
    def __init__(self, repo: IPurchaseRequestLineRepository) -> None:
        self._repo = repo

    async def execute(
        self, line_id: str, data: PurchaseRequestLineUpdate
    ) -> PurchaseRequestLineResult | None:
        return await self._repo.update(line_id, data)
