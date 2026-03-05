"""Spare part repository implementation."""

from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.spare_part import (
    SparePartCreate,
    SparePartResult,
    SparePartUpdate,
)
from app.infrastructure.persistence.models.spare_part import SparePart


def _float(v: Decimal | None) -> float | None:
    return float(v) if v is not None else None


def _to_result(s: SparePart) -> SparePartResult:
    return SparePartResult(
        id=s.id,
        code=s.code,
        name=s.name,
        description=s.description,
        part_number=s.part_number,
        category_id=s.category_id,
        unit_of_measure=s.unit_of_measure,
        reorder_level=_float(s.reorder_level),
        quantity_on_hand=float(s.quantity_on_hand),
        branch_id=s.branch_id,
        standard_cost_amount=_float(s.standard_cost_amount),
        standard_cost_currency=s.standard_cost_currency,
        is_active=s.is_active,
        created_at=s.created_at,
        updated_at=s.updated_at,
    )


class SparePartRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, id: str) -> SparePartResult | None:
        r = await self._session.execute(select(SparePart).where(SparePart.id == id))
        row = r.scalar_one_or_none()
        return _to_result(row) if row else None

    async def list(self) -> list[SparePartResult]:
        r = await self._session.execute(select(SparePart).order_by(SparePart.name))
        return [_to_result(s) for s in r.scalars().all()]

    async def create(self, data: SparePartCreate) -> SparePartResult:
        s = SparePart(
            code=data.code.strip(),
            name=data.name.strip(),
            unit_of_measure=data.unit_of_measure.strip(),
            description=data.description.strip() if data.description else None,
            part_number=data.part_number.strip() if data.part_number else None,
            category_id=data.category_id,
            reorder_level=data.reorder_level,
            quantity_on_hand=Decimal(str(data.quantity_on_hand)),
            branch_id=data.branch_id,
            standard_cost_amount=data.standard_cost_amount,
            standard_cost_currency=data.standard_cost_currency,
            is_active=data.is_active,
        )
        self._session.add(s)
        await self._session.flush()
        return _to_result(s)

    async def update(self, id: str, data: SparePartUpdate) -> SparePartResult | None:
        r = await self._session.execute(select(SparePart).where(SparePart.id == id))
        row = r.scalar_one_or_none()
        if row is None:
            return None
        if data.code is not None:
            row.code = data.code.strip()
        if data.name is not None:
            row.name = data.name.strip()
        if data.description is not None:
            row.description = data.description.strip() or None
        if data.part_number is not None:
            row.part_number = data.part_number.strip() or None
        if data.category_id is not None:
            row.category_id = data.category_id
        if data.unit_of_measure is not None:
            row.unit_of_measure = data.unit_of_measure.strip()
        if data.reorder_level is not None:
            row.reorder_level = Decimal(str(data.reorder_level))
        if data.quantity_on_hand is not None:
            row.quantity_on_hand = Decimal(str(data.quantity_on_hand))
        if data.branch_id is not None:
            row.branch_id = data.branch_id
        if data.standard_cost_amount is not None:
            row.standard_cost_amount = data.standard_cost_amount
        if data.standard_cost_currency is not None:
            row.standard_cost_currency = data.standard_cost_currency
        if data.is_active is not None:
            row.is_active = data.is_active
        await self._session.flush()
        return _to_result(row)
