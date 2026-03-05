"""Delivery note repository implementation."""

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.delivery_note import DeliveryNoteCreate, DeliveryNoteResult
from app.domain.enums import DeliveryNoteStatus
from app.infrastructure.persistence.models.delivery_note import DeliveryNote


def _to_result(d: DeliveryNote) -> DeliveryNoteResult:
    """Map ORM to DTO."""
    return DeliveryNoteResult(
        id=d.id,
        lpo_id=d.lpo_id,
        amount_minor=d.amount_minor,
        currency=d.currency,
        status=DeliveryNoteStatus(d.status),
        delivered_at=d.delivered_at,
        created_at=d.created_at,
        updated_at=d.updated_at,
    )


class DeliveryNoteRepository:
    """Implements IDeliveryNoteRepository."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, id: str) -> DeliveryNoteResult | None:
        """Return delivery note by id or None."""
        result = await self._session.execute(
            select(DeliveryNote).where(DeliveryNote.id == id)
        )
        row = result.scalar_one_or_none()
        return _to_result(row) if row else None

    async def list_by_lpo_id(self, lpo_id: str) -> list[DeliveryNoteResult]:
        """Return all delivery notes for an LPO."""
        result = await self._session.execute(
            select(DeliveryNote)
            .where(DeliveryNote.lpo_id == lpo_id)
            .order_by(DeliveryNote.created_at.desc())
        )
        rows = result.scalars().all()
        return [_to_result(d) for d in rows]

    async def create(self, data: DeliveryNoteCreate) -> DeliveryNoteResult:
        """Create a delivery note."""
        d = DeliveryNote(
            lpo_id=data.lpo_id,
            amount_minor=data.amount_minor,
            currency=data.currency,
            status=DeliveryNoteStatus.RECORDED.value,
        )
        self._session.add(d)
        await self._session.flush()
        return _to_result(d)

    async def sum_amount_by_lpo_id(self, lpo_id: str) -> int:
        """Return total delivered amount (minor units) for an LPO."""
        result = await self._session.execute(
            select(func.coalesce(func.sum(DeliveryNote.amount_minor), 0)).where(
                DeliveryNote.lpo_id == lpo_id
            )
        )
        value = result.scalar()
        return int(value) if value is not None else 0
