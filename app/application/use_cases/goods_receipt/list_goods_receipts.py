from app.application.dtos.goods_receipt import GoodsReceiptResult
from app.application.interfaces.repositories import IGoodsReceiptRepository


class ListGoodsReceiptsUseCase:
    def __init__(self, repo: IGoodsReceiptRepository) -> None:
        self._repo = repo

    async def execute(self, purchase_order_id: str) -> list[GoodsReceiptResult]:
        return await self._repo.list_by_purchase_order_id(purchase_order_id)
