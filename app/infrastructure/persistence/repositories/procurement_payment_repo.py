"""Procurement payment repository implementation."""

from __future__ import annotations

from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.procurement_invoice import (
    ProcurementPaymentCreate,
    ProcurementPaymentResult,
)
from app.infrastructure.persistence.models.procurement_payment import (
    ProcurementPayment as ProcurementPaymentModel,
)


def _to_result(m: ProcurementPaymentModel) -> ProcurementPaymentResult:
    from datetime import date

    return ProcurementPaymentResult(
        id=m.id,
        payment_reference=m.payment_reference,
        procurement_invoice_id=m.procurement_invoice_id,
        amount=Decimal(str(m.amount)),
        currency=m.currency,
        payment_date=m.payment_date,
        payment_method=m.payment_method,
        bank_reference=m.bank_reference,
        notes=m.notes,
        created_at=m.created_at,
        created_by=m.created_by,
    )


class ProcurementPaymentRepository:
    """Implements IProcurementPaymentRepository."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def list_by_invoice_id(
        self, procurement_invoice_id: str
    ) -> list[ProcurementPaymentResult]:
        result = await self._session.execute(
            select(ProcurementPaymentModel)
            .where(
                ProcurementPaymentModel.procurement_invoice_id
                == procurement_invoice_id
            )
            .order_by(ProcurementPaymentModel.payment_date.desc())
        )
        rows = result.scalars().all()
        return [_to_result(r) for r in rows]

    async def create(self, data: ProcurementPaymentCreate) -> ProcurementPaymentResult:
        m = ProcurementPaymentModel(
            payment_reference=data.payment_reference,
            procurement_invoice_id=data.procurement_invoice_id,
            amount=data.amount,
            currency=data.currency,
            payment_date=data.payment_date,
            payment_method=data.payment_method,
            bank_reference=data.bank_reference,
            notes=data.notes,
            created_by=data.created_by,
        )
        self._session.add(m)
        await self._session.flush()
        return _to_result(m)
