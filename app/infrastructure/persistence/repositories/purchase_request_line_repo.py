"""Purchase request line repository implementation."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.purchase_request import (
    PurchaseRequestLineCreate,
    PurchaseRequestLineResult,
    PurchaseRequestLineUpdate,
)
from app.infrastructure.persistence.models.purchase_request_line import (
    PurchaseRequestLine as PurchaseRequestLineModel,
)


def _to_result(m: PurchaseRequestLineModel) -> PurchaseRequestLineResult:
    return PurchaseRequestLineResult(
        id=m.id,
        purchase_request_id=m.purchase_request_id,
        line_number=m.line_number,
        description=m.description,
        quantity=m.quantity,
        unit_of_measure=m.unit_of_measure,
        estimated_unit_price=m.estimated_unit_price,
        estimated_total_amount=m.estimated_total_amount,
        currency=m.currency,
        asset_category_id=m.asset_category_id,
        notes=m.notes,
        created_at=m.created_at,
        updated_at=m.updated_at,
    )


class PurchaseRequestLineRepository:
    """Implements IPurchaseRequestLineRepository."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, id: str) -> PurchaseRequestLineResult | None:
        result = await self._session.execute(
            select(PurchaseRequestLineModel).where(PurchaseRequestLineModel.id == id)
        )
        row = result.scalar_one_or_none()
        return _to_result(row) if row else None

    async def list_by_purchase_request_id(
        self, purchase_request_id: str
    ) -> list[PurchaseRequestLineResult]:
        result = await self._session.execute(
            select(PurchaseRequestLineModel)
            .where(PurchaseRequestLineModel.purchase_request_id == purchase_request_id)
            .order_by(PurchaseRequestLineModel.line_number)
        )
        rows = result.scalars().all()
        return [_to_result(r) for r in rows]

    async def create(self, data: PurchaseRequestLineCreate) -> PurchaseRequestLineResult:
        m = PurchaseRequestLineModel(
            purchase_request_id=data.purchase_request_id,
            line_number=data.line_number,
            description=data.description,
            quantity=data.quantity,
            unit_of_measure=data.unit_of_measure,
            estimated_unit_price=data.estimated_unit_price,
            estimated_total_amount=data.estimated_total_amount,
            currency=data.currency,
            asset_category_id=data.asset_category_id,
            notes=data.notes,
        )
        self._session.add(m)
        await self._session.flush()
        return _to_result(m)

    async def update(
        self, id: str, data: PurchaseRequestLineUpdate
    ) -> PurchaseRequestLineResult | None:
        result = await self._session.execute(
            select(PurchaseRequestLineModel).where(PurchaseRequestLineModel.id == id)
        )
        m = result.scalar_one_or_none()
        if m is None:
            return None
        if data.line_number is not None:
            m.line_number = data.line_number
        if data.description is not None:
            m.description = data.description
        if data.quantity is not None:
            m.quantity = data.quantity
        if data.unit_of_measure is not None:
            m.unit_of_measure = data.unit_of_measure
        if data.estimated_unit_price is not None:
            m.estimated_unit_price = data.estimated_unit_price
        if data.estimated_total_amount is not None:
            m.estimated_total_amount = data.estimated_total_amount
        if data.currency is not None:
            m.currency = data.currency
        if data.asset_category_id is not None:
            m.asset_category_id = data.asset_category_id
        if data.notes is not None:
            m.notes = data.notes
        await self._session.flush()
        return _to_result(m)
