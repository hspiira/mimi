"""Warranty repository implementation."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.warranty import WarrantyCreate, WarrantyResult, WarrantyUpdate
from app.infrastructure.persistence.models.warranty import Warranty


def _to_result(w: Warranty) -> WarrantyResult:
    return WarrantyResult(
        id=w.id,
        asset_id=w.asset_id,
        vendor_id=w.vendor_id,
        warranty_type=w.warranty_type,
        start_date=w.start_date,
        end_date=w.end_date,
        status=w.status,
        reference_number=w.reference_number,
        terms=w.terms,
        created_at=w.created_at,
        updated_at=w.updated_at,
    )


class WarrantyRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, id: str) -> WarrantyResult | None:
        r = await self._session.execute(select(Warranty).where(Warranty.id == id))
        row = r.scalar_one_or_none()
        return _to_result(row) if row else None

    async def list(self, asset_id: str | None = None) -> list[WarrantyResult]:
        q = select(Warranty).order_by(Warranty.start_date.desc())
        if asset_id is not None:
            q = q.where(Warranty.asset_id == asset_id)
        r = await self._session.execute(q)
        return [_to_result(w) for w in r.scalars().all()]

    async def create(self, data: WarrantyCreate) -> WarrantyResult:
        w = Warranty(
            asset_id=data.asset_id,
            start_date=data.start_date,
            end_date=data.end_date,
            status=data.status,
            vendor_id=data.vendor_id,
            warranty_type=data.warranty_type,
            reference_number=(
                data.reference_number.strip() if data.reference_number else None
            ),
            terms=data.terms.strip() if data.terms else None,
        )
        self._session.add(w)
        await self._session.flush()
        return _to_result(w)

    async def update(self, id: str, data: WarrantyUpdate) -> WarrantyResult | None:
        r = await self._session.execute(select(Warranty).where(Warranty.id == id))
        row = r.scalar_one_or_none()
        if row is None:
            return None
        if data.vendor_id is not None:
            row.vendor_id = data.vendor_id
        if data.warranty_type is not None:
            row.warranty_type = data.warranty_type
        if data.start_date is not None:
            row.start_date = data.start_date
        if data.end_date is not None:
            row.end_date = data.end_date
        if data.status is not None:
            row.status = data.status
        if data.reference_number is not None:
            row.reference_number = data.reference_number.strip() or None
        if data.terms is not None:
            row.terms = data.terms.strip() or None
        await self._session.flush()
        return _to_result(row)
