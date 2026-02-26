"""Payment repository implementation."""

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.payment import PaymentCreate, PaymentResult
from app.domain.enums import PaymentStatus
from app.infrastructure.persistence.models.payment import Payment


def _to_result(p: Payment) -> PaymentResult:
    """Map ORM to DTO."""
    return PaymentResult(
        id=p.id,
        invoice_id=p.invoice_id,
        amount_minor=p.amount_minor,
        currency=p.currency,
        status=PaymentStatus(p.status),
        paid_at=p.paid_at,
        created_at=p.created_at,
        updated_at=p.updated_at,
    )


class PaymentRepository:
    """Implements IPaymentRepository."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, id: str) -> PaymentResult | None:
        """Return payment by id or None."""
        result = await self._session.execute(
            select(Payment).where(Payment.id == id)
        )
        row = result.scalar_one_or_none()
        return _to_result(row) if row else None

    async def list_by_invoice_id(self, invoice_id: str) -> list[PaymentResult]:
        """Return all payments for an invoice."""
        result = await self._session.execute(
            select(Payment)
            .where(Payment.invoice_id == invoice_id)
            .order_by(Payment.created_at.desc())
        )
        rows = result.scalars().all()
        return [_to_result(p) for p in rows]

    async def create(self, data: PaymentCreate) -> PaymentResult:
        """Create a payment."""
        p = Payment(
            invoice_id=data.invoice_id,
            amount_minor=data.amount_minor,
            currency=data.currency,
            status=PaymentStatus.RECORDED.value,
        )
        self._session.add(p)
        await self._session.flush()
        return _to_result(p)

    async def sum_amount_by_invoice_id(self, invoice_id: str) -> int:
        """Return total paid amount (minor units) for an invoice."""
        result = await self._session.execute(
            select(func.coalesce(func.sum(Payment.amount_minor), 0)).where(
                Payment.invoice_id == invoice_id
            )
        )
        value = result.scalar()
        return int(value) if value is not None else 0
