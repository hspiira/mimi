"""Quotation repository implementation."""

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.quotation import QuotationCreate, QuotationResult
from app.domain.entities.quotation import Quotation as QuotationEntity
from app.domain.enums import QuotationStatus
from app.infrastructure.persistence.mappers.quotation_mapper import (
    quotation_to_entity,
    update_quotation_orm_from_entity,
)
from app.infrastructure.persistence.models.quotation import (
    Quotation as QuotationModel,
)


def _to_result(q: QuotationModel) -> QuotationResult:
    """Map ORM to DTO."""
    return QuotationResult(
        id=q.id,
        purchase_request_id=q.purchase_request_id,
        supplier_id=q.supplier_id,
        amount_minor=q.amount_minor,
        currency=q.currency,
        status=QuotationStatus(q.status),
        created_at=q.created_at,
        updated_at=q.updated_at,
    )


class QuotationRepository:
    """Implements IQuotationRepository."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, id: str) -> QuotationResult | None:
        """Return quotation by id or None."""
        result = await self._session.execute(
            select(QuotationModel).where(QuotationModel.id == id)
        )
        row = result.scalar_one_or_none()
        return _to_result(row) if row else None

    async def get_entity_by_id(self, id: str) -> QuotationEntity | None:
        """Return quotation as domain entity or None."""
        result = await self._session.execute(
            select(QuotationModel).where(QuotationModel.id == id)
        )
        row = result.scalar_one_or_none()
        return quotation_to_entity(row) if row else None

    async def list_by_purchase_request_id(self, purchase_request_id: str) -> list[QuotationResult]:
        """Return all quotations for a purchase request."""
        result = await self._session.execute(
            select(QuotationModel)
            .where(QuotationModel.purchase_request_id == purchase_request_id)
            .order_by(QuotationModel.created_at.desc())
        )
        rows = result.scalars().all()
        return [_to_result(q) for q in rows]

    async def create(self, data: QuotationCreate) -> QuotationResult:
        """Create a quotation (status PENDING)."""
        q = QuotationModel(
            purchase_request_id=data.purchase_request_id,
            supplier_id=data.supplier_id,
            amount_minor=data.amount_minor,
            currency=data.currency,
            status=QuotationStatus.PENDING.value,
        )
        self._session.add(q)
        await self._session.flush()
        return _to_result(q)

    async def update_status(
        self, id: str, new_status: QuotationStatus
    ) -> QuotationResult | None:
        """Update status; return updated result or None if not found."""
        result = await self._session.execute(
            select(QuotationModel).where(QuotationModel.id == id)
        )
        row = result.scalar_one_or_none()
        if row is None:
            return None
        row.status = new_status.value
        await self._session.flush()
        return _to_result(row)

    async def update_from_entity(self, entity: QuotationEntity) -> None:
        """Update persisted state from domain entity."""
        result = await self._session.execute(
            select(QuotationModel).where(QuotationModel.id == entity.id)
        )
        row = result.scalar_one_or_none()
        if row is not None:
            update_quotation_orm_from_entity(row, entity)
            await self._session.flush()

    async def count_accepted_by_purchase_request_id(self, purchase_request_id: str) -> int:
        """Return count of accepted quotations for a purchase request."""
        result = await self._session.execute(
            select(func.count(QuotationModel.id)).where(
                QuotationModel.purchase_request_id == purchase_request_id,
                QuotationModel.status == QuotationStatus.ACCEPTED.value,
            )
        )
        return result.scalar() or 0
