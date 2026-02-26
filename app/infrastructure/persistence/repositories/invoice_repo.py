"""Invoice repository implementation."""

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.invoice import InvoiceCreate, InvoiceResult
from app.domain.enums import InvoiceStatus
from app.infrastructure.persistence.models.invoice import Invoice


def _to_result(i: Invoice) -> InvoiceResult:
    """Map ORM to DTO."""
    return InvoiceResult(
        id=i.id,
        lpo_id=i.lpo_id,
        amount_minor=i.amount_minor,
        currency=i.currency,
        status=InvoiceStatus(i.status),
        created_at=i.created_at,
        updated_at=i.updated_at,
    )


class InvoiceRepository:
    """Implements IInvoiceRepository."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, id: str) -> InvoiceResult | None:
        """Return invoice by id or None."""
        result = await self._session.execute(
            select(Invoice).where(Invoice.id == id)
        )
        row = result.scalar_one_or_none()
        return _to_result(row) if row else None

    async def list_by_lpo_id(self, lpo_id: str) -> list[InvoiceResult]:
        """Return all invoices for an LPO."""
        result = await self._session.execute(
            select(Invoice)
            .where(Invoice.lpo_id == lpo_id)
            .order_by(Invoice.created_at.desc())
        )
        rows = result.scalars().all()
        return [_to_result(i) for i in rows]

    async def create(self, data: InvoiceCreate) -> InvoiceResult:
        """Create an invoice."""
        i = Invoice(
            lpo_id=data.lpo_id,
            amount_minor=data.amount_minor,
            currency=data.currency,
            status=InvoiceStatus.RECORDED.value,
        )
        self._session.add(i)
        await self._session.flush()
        return _to_result(i)

    async def sum_amount_by_lpo_id(self, lpo_id: str) -> int:
        """Return total invoiced amount (minor units) for an LPO."""
        result = await self._session.execute(
            select(func.coalesce(func.sum(Invoice.amount_minor), 0)).where(
                Invoice.lpo_id == lpo_id
            )
        )
        value = result.scalar()
        return int(value) if value is not None else 0
