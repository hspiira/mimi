"""Goods receipt repository implementation."""

from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.goods_receipt import (
    GoodsReceiptCreate,
    GoodsReceiptResult,
)
from app.infrastructure.persistence.models.goods_receipt import (
    GoodsReceipt as GoodsReceiptModel,
)
from app.infrastructure.persistence.models.goods_receipt_line import (
    GoodsReceiptLine as GoodsReceiptLineModel,
)


def _to_result(m: GoodsReceiptModel) -> GoodsReceiptResult:
    return GoodsReceiptResult(
        id=m.id,
        receipt_number=m.receipt_number,
        purchase_order_id=m.purchase_order_id,
        received_at=m.received_at,
        received_by_user_id=m.received_by_user_id,
        branch_id=m.branch_id,
        notes=m.notes,
        created_at=m.created_at,
        created_by=m.created_by,
    )


class GoodsReceiptRepository:
    """Implements IGoodsReceiptRepository."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, id: str) -> GoodsReceiptResult | None:
        result = await self._session.execute(
            select(GoodsReceiptModel).where(GoodsReceiptModel.id == id)
        )
        row = result.scalar_one_or_none()
        return _to_result(row) if row else None

    async def list_by_purchase_order_id(
        self, purchase_order_id: str
    ) -> list[GoodsReceiptResult]:
        result = await self._session.execute(
            select(GoodsReceiptModel)
            .where(GoodsReceiptModel.purchase_order_id == purchase_order_id)
            .order_by(GoodsReceiptModel.received_at.desc())
        )
        rows = result.scalars().all()
        return [_to_result(r) for r in rows]

    async def create(self, data: GoodsReceiptCreate) -> GoodsReceiptResult:
        kwargs = dict(
            receipt_number=data.receipt_number,
            purchase_order_id=data.purchase_order_id,
            received_by_user_id=data.received_by_user_id,
            branch_id=data.branch_id,
            notes=data.notes,
            created_by=data.created_by,
        )
        if data.received_at is not None:
            kwargs["received_at"] = data.received_at
        m = GoodsReceiptModel(**kwargs)
        self._session.add(m)
        await self._session.flush()
        for line in data.lines or []:
            line_m = GoodsReceiptLineModel(
                goods_receipt_id=m.id,
                purchase_order_line_id=line.purchase_order_line_id,
                quantity_received=line.quantity_received,
            )
            self._session.add(line_m)
        await self._session.flush()
        return _to_result(m)
