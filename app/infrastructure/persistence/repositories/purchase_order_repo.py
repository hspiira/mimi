"""Purchase order repository implementation."""

from __future__ import annotations

from datetime import date
from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.purchase_order import (
    PurchaseOrderCreate,
    PurchaseOrderLineCreate,
    PurchaseOrderLineResult,
    PurchaseOrderLineUpdate,
    PurchaseOrderResult,
    PurchaseOrderUpdate,
)
from app.infrastructure.persistence.models.purchase_order import (
    PurchaseOrder as PurchaseOrderModel,
)
from app.infrastructure.persistence.models.purchase_order_line import (
    PurchaseOrderLine as PurchaseOrderLineModel,
)


def _po_to_result(m: PurchaseOrderModel) -> PurchaseOrderResult:
    return PurchaseOrderResult(
        id=m.id,
        po_number=m.po_number,
        purchase_request_id=m.purchase_request_id,
        vendor_id=m.vendor_id,
        status=m.status,
        order_date=m.order_date,
        requested_delivery_date=m.requested_delivery_date,
        branch_id=m.branch_id,
        cost_center_id=m.cost_center_id,
        total_amount=m.total_amount,
        currency=m.currency,
        sent_to_vendor_at=m.sent_to_vendor_at,
        acknowledged_at=m.acknowledged_at,
        closed_at=m.closed_at,
        notes=m.notes,
        created_at=m.created_at,
        updated_at=m.updated_at,
    )


def _line_to_result(m: PurchaseOrderLineModel) -> PurchaseOrderLineResult:
    return PurchaseOrderLineResult(
        id=m.id,
        purchase_order_id=m.purchase_order_id,
        line_number=m.line_number,
        purchase_request_line_id=m.purchase_request_line_id,
        description=m.description,
        quantity_ordered=m.quantity_ordered,
        quantity_received=m.quantity_received,
        quantity_invoiced=m.quantity_invoiced,
        unit_price=m.unit_price,
        total_amount=m.total_amount,
        currency=m.currency,
        asset_category_id=m.asset_category_id,
        asset_id=m.asset_id,
        created_at=m.created_at,
        updated_at=m.updated_at,
    )


class PurchaseOrderRepository:
    """Implements IPurchaseOrderRepository."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, id: str) -> PurchaseOrderResult | None:
        result = await self._session.execute(
            select(PurchaseOrderModel).where(PurchaseOrderModel.id == id)
        )
        row = result.scalar_one_or_none()
        return _po_to_result(row) if row else None

    async def list(
        self,
        purchase_request_id: str | None = None,
        vendor_id: str | None = None,
    ) -> list[PurchaseOrderResult]:
        q = select(PurchaseOrderModel).order_by(
            PurchaseOrderModel.order_date.desc(),
            PurchaseOrderModel.created_at.desc(),
        )
        if purchase_request_id is not None:
            q = q.where(PurchaseOrderModel.purchase_request_id == purchase_request_id)
        if vendor_id is not None:
            q = q.where(PurchaseOrderModel.vendor_id == vendor_id)
        result = await self._session.execute(q)
        rows = result.scalars().all()
        return [_po_to_result(r) for r in rows]

    async def create(self, data: PurchaseOrderCreate) -> PurchaseOrderResult:
        m = PurchaseOrderModel(
            po_number=data.po_number,
            vendor_id=data.vendor_id,
            order_date=data.order_date,
            purchase_request_id=data.purchase_request_id,
            status=data.status,
            requested_delivery_date=data.requested_delivery_date,
            branch_id=data.branch_id,
            cost_center_id=data.cost_center_id,
            total_amount=data.total_amount,
            currency=data.currency,
            notes=data.notes,
            created_by=data.created_by,
            updated_by=data.updated_by,
        )
        self._session.add(m)
        await self._session.flush()
        return _po_to_result(m)

    async def update(
        self, id: str, data: PurchaseOrderUpdate
    ) -> PurchaseOrderResult | None:
        result = await self._session.execute(
            select(PurchaseOrderModel).where(PurchaseOrderModel.id == id)
        )
        m = result.scalar_one_or_none()
        if m is None:
            return None
        if data.status is not None:
            m.status = data.status
        if data.requested_delivery_date is not None:
            m.requested_delivery_date = data.requested_delivery_date
        if data.branch_id is not None:
            m.branch_id = data.branch_id
        if data.cost_center_id is not None:
            m.cost_center_id = data.cost_center_id
        if data.total_amount is not None:
            m.total_amount = data.total_amount
        if data.sent_to_vendor_at is not None:
            m.sent_to_vendor_at = data.sent_to_vendor_at
        if data.acknowledged_at is not None:
            m.acknowledged_at = data.acknowledged_at
        if data.closed_at is not None:
            m.closed_at = data.closed_at
        if data.notes is not None:
            m.notes = data.notes
        if data.updated_by is not None:
            m.updated_by = data.updated_by
        await self._session.flush()
        return _po_to_result(m)

    async def list_lines(self, purchase_order_id: str) -> list[PurchaseOrderLineResult]:
        result = await self._session.execute(
            select(PurchaseOrderLineModel)
            .where(PurchaseOrderLineModel.purchase_order_id == purchase_order_id)
            .order_by(PurchaseOrderLineModel.line_number)
        )
        rows = result.scalars().all()
        return [_line_to_result(r) for r in rows]

    async def get_line_by_id(self, line_id: str) -> PurchaseOrderLineResult | None:
        result = await self._session.execute(
            select(PurchaseOrderLineModel).where(PurchaseOrderLineModel.id == line_id)
        )
        row = result.scalar_one_or_none()
        return _line_to_result(row) if row else None

    async def create_line(
        self, purchase_order_id: str, data: PurchaseOrderLineCreate
    ) -> PurchaseOrderLineResult:
        m = PurchaseOrderLineModel(
            purchase_order_id=purchase_order_id,
            line_number=data.line_number,
            purchase_request_line_id=data.purchase_request_line_id,
            description=data.description,
            quantity_ordered=data.quantity_ordered,
            unit_price=data.unit_price,
            total_amount=data.total_amount,
            currency=data.currency,
            asset_category_id=data.asset_category_id,
            asset_id=data.asset_id,
        )
        self._session.add(m)
        await self._session.flush()
        return _line_to_result(m)

    async def update_line(
        self, line_id: str, data: PurchaseOrderLineUpdate
    ) -> PurchaseOrderLineResult | None:
        result = await self._session.execute(
            select(PurchaseOrderLineModel).where(PurchaseOrderLineModel.id == line_id)
        )
        m = result.scalar_one_or_none()
        if m is None:
            return None
        if data.quantity_received is not None:
            m.quantity_received = data.quantity_received
        if data.quantity_invoiced is not None:
            m.quantity_invoiced = data.quantity_invoiced
        if data.unit_price is not None:
            m.unit_price = data.unit_price
        if data.total_amount is not None:
            m.total_amount = data.total_amount
        if data.asset_id is not None:
            m.asset_id = data.asset_id
        await self._session.flush()
        return _line_to_result(m)

    async def add_received_quantity(
        self, line_id: str, quantity: Decimal
    ) -> PurchaseOrderLineResult | None:
        """Add quantity to quantity_received on a PO line (e.g. on goods receipt)."""
        result = await self._session.execute(
            select(PurchaseOrderLineModel).where(PurchaseOrderLineModel.id == line_id)
        )
        m = result.scalar_one_or_none()
        if m is None:
            return None
        m.quantity_received = (m.quantity_received or Decimal("0")) + quantity
        await self._session.flush()
        return _line_to_result(m)
