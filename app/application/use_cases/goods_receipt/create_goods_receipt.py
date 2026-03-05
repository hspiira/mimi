from app.application.dtos.goods_receipt import GoodsReceiptCreate, GoodsReceiptResult
from app.application.interfaces.repositories import (
    IGoodsReceiptRepository,
    IPurchaseOrderRepository,
)
from app.domain.exceptions import ValidationException


class CreateGoodsReceiptUseCase:
    def __init__(
        self,
        receipt_repo: IGoodsReceiptRepository,
        order_repo: IPurchaseOrderRepository,
    ) -> None:
        self._receipt_repo = receipt_repo
        self._order_repo = order_repo

    async def execute(self, data: GoodsReceiptCreate) -> GoodsReceiptResult:
        receipt = await self._receipt_repo.create(data)
        for line in data.lines or []:
            updated = await self._order_repo.add_received_quantity(
                line.purchase_order_line_id,
                line.quantity_received,
            )
            if updated is None:
                raise ValidationException(
                    f"Purchase order line not found: {line.purchase_order_line_id}",
                    field="lines",
                )
        return receipt
