"""Procurement invoice repository implementation."""

from __future__ import annotations

from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.procurement_invoice import (
    ProcurementInvoiceCreate,
    ProcurementInvoiceResult,
    ProcurementInvoiceUpdate,
)
from app.infrastructure.persistence.models.procurement_invoice import (
    ProcurementInvoice as ProcurementInvoiceModel,
)
from app.infrastructure.persistence.models.procurement_invoice_line import (
    ProcurementInvoiceLine as ProcurementInvoiceLineModel,
)


def _to_result(m: ProcurementInvoiceModel) -> ProcurementInvoiceResult:
    return ProcurementInvoiceResult(
        id=m.id,
        invoice_number=m.invoice_number,
        vendor_invoice_number=m.vendor_invoice_number,
        purchase_order_id=m.purchase_order_id,
        vendor_id=m.vendor_id,
        invoice_date=m.invoice_date,
        due_date=m.due_date,
        total_amount=Decimal(str(m.total_amount)),
        tax_amount=Decimal(str(m.tax_amount)) if m.tax_amount is not None else None,
        currency=m.currency,
        status=m.status,
        paid_amount=Decimal(str(m.paid_amount)),
        notes=m.notes,
        created_at=m.created_at,
        updated_at=m.updated_at,
    )


class ProcurementInvoiceRepository:
    """Implements IProcurementInvoiceRepository."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, id: str) -> ProcurementInvoiceResult | None:
        result = await self._session.execute(
            select(ProcurementInvoiceModel).where(ProcurementInvoiceModel.id == id)
        )
        row = result.scalar_one_or_none()
        return _to_result(row) if row else None

    async def list_by_purchase_order_id(
        self, purchase_order_id: str
    ) -> list[ProcurementInvoiceResult]:
        result = await self._session.execute(
            select(ProcurementInvoiceModel)
            .where(ProcurementInvoiceModel.purchase_order_id == purchase_order_id)
            .order_by(ProcurementInvoiceModel.invoice_date.desc())
        )
        rows = result.scalars().all()
        return [_to_result(r) for r in rows]

    async def create(self, data: ProcurementInvoiceCreate) -> ProcurementInvoiceResult:
        m = ProcurementInvoiceModel(
            invoice_number=data.invoice_number,
            vendor_invoice_number=data.vendor_invoice_number,
            purchase_order_id=data.purchase_order_id,
            vendor_id=data.vendor_id,
            invoice_date=data.invoice_date,
            due_date=data.due_date,
            total_amount=data.total_amount,
            tax_amount=data.tax_amount,
            currency=data.currency,
            status=data.status,
            notes=data.notes,
            created_by=data.created_by,
            updated_by=data.updated_by,
        )
        self._session.add(m)
        await self._session.flush()
        for line in data.lines or []:
            line_m = ProcurementInvoiceLineModel(
                invoice_id=m.id,
                purchase_order_line_id=line.purchase_order_line_id,
                line_number=line.line_number,
                quantity=line.quantity,
                unit_price=line.unit_price,
                total_amount=line.total_amount,
            )
            self._session.add(line_m)
        await self._session.flush()
        return _to_result(m)

    async def update(
        self, id: str, data: ProcurementInvoiceUpdate
    ) -> ProcurementInvoiceResult | None:
        result = await self._session.execute(
            select(ProcurementInvoiceModel).where(ProcurementInvoiceModel.id == id)
        )
        m = result.scalar_one_or_none()
        if m is None:
            return None
        if data.status is not None:
            m.status = data.status
        if data.paid_amount is not None:
            m.paid_amount = data.paid_amount
        if data.notes is not None:
            m.notes = data.notes
        if data.updated_by is not None:
            m.updated_by = data.updated_by
        await self._session.flush()
        return _to_result(m)
