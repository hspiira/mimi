"""Repair order repository implementation."""

from __future__ import annotations

from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.repair_order import (
    RepairOrderCreate,
    RepairOrderResult,
    RepairOrderStatusHistoryResult,
    RepairOrderUpdate,
    RepairSparePartUsageCreate,
    RepairSparePartUsageResult,
)
from app.infrastructure.persistence.models.repair_order import RepairOrder
from app.infrastructure.persistence.models.repair_order_status_history import (
    RepairOrderStatusHistory,
)
from app.infrastructure.persistence.models.repair_spare_part_usage import (
    RepairSparePartUsage,
)


def _float(v) -> float | None:
    if v is None:
        return None
    return float(v)


def _to_result(r: RepairOrder) -> RepairOrderResult:
    return RepairOrderResult(
        id=r.id,
        repair_number=r.repair_number,
        asset_id=r.asset_id,
        fault_report_id=r.fault_report_id,
        repair_type=r.repair_type,
        status=r.status,
        vendor_id=r.vendor_id,
        vendor_reference=r.vendor_reference,
        requested_at=r.requested_at,
        approved_at=r.approved_at,
        started_at=r.started_at,
        completed_at=r.completed_at,
        estimated_cost_amount=_float(r.estimated_cost_amount),
        estimated_cost_currency=r.estimated_cost_currency,
        actual_cost_amount=_float(r.actual_cost_amount),
        actual_cost_currency=r.actual_cost_currency,
        branch_id=r.branch_id,
        notes=r.notes,
        created_at=r.created_at,
        updated_at=r.updated_at,
    )


def _to_status_result(h: RepairOrderStatusHistory) -> RepairOrderStatusHistoryResult:
    return RepairOrderStatusHistoryResult(
        id=h.id,
        repair_order_id=h.repair_order_id,
        from_status=h.from_status,
        to_status=h.to_status,
        effective_at=h.effective_at,
        changed_by=h.changed_by,
        notes=h.notes,
        created_at=h.created_at,
    )


def _to_usage_result(u: RepairSparePartUsage) -> RepairSparePartUsageResult:
    return RepairSparePartUsageResult(
        id=u.id,
        repair_order_id=u.repair_order_id,
        spare_part_id=u.spare_part_id,
        quantity=float(u.quantity),
        unit_cost_amount=_float(u.unit_cost_amount),
        unit_cost_currency=u.unit_cost_currency,
        total_cost_amount=_float(u.total_cost_amount),
        notes=u.notes,
        created_at=u.created_at,
    )


class RepairOrderRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, id: str) -> RepairOrderResult | None:
        r = await self._session.execute(select(RepairOrder).where(RepairOrder.id == id))
        row = r.scalar_one_or_none()
        return _to_result(row) if row else None

    async def list(self, asset_id: str | None = None) -> list[RepairOrderResult]:
        q = select(RepairOrder).order_by(RepairOrder.requested_at.desc())
        if asset_id is not None:
            q = q.where(RepairOrder.asset_id == asset_id)
        r = await self._session.execute(q)
        return [_to_result(ro) for ro in r.scalars().all()]

    async def create(self, data: RepairOrderCreate) -> RepairOrderResult:
        ro = RepairOrder(
            repair_number=data.repair_number.strip(),
            asset_id=data.asset_id,
            repair_type=data.repair_type,
            fault_report_id=data.fault_report_id,
            vendor_id=data.vendor_id,
            vendor_reference=data.vendor_reference.strip() if data.vendor_reference else None,
            status=data.status,
            estimated_cost_amount=data.estimated_cost_amount,
            estimated_cost_currency=data.estimated_cost_currency,
            branch_id=data.branch_id,
            notes=data.notes.strip() if data.notes else None,
            created_by=data.created_by,
            updated_by=data.updated_by,
        )
        self._session.add(ro)
        await self._session.flush()
        return _to_result(ro)

    async def update(self, id: str, data: RepairOrderUpdate) -> RepairOrderResult | None:
        r = await self._session.execute(select(RepairOrder).where(RepairOrder.id == id))
        row = r.scalar_one_or_none()
        if row is None:
            return None
        if data.status is not None:
            row.status = data.status
        if data.vendor_id is not None:
            row.vendor_id = data.vendor_id
        if data.vendor_reference is not None:
            row.vendor_reference = data.vendor_reference.strip() or None
        if data.approved_at is not None:
            row.approved_at = data.approved_at
        if data.started_at is not None:
            row.started_at = data.started_at
        if data.completed_at is not None:
            row.completed_at = data.completed_at
        if data.estimated_cost_amount is not None:
            row.estimated_cost_amount = data.estimated_cost_amount
        if data.estimated_cost_currency is not None:
            row.estimated_cost_currency = data.estimated_cost_currency
        if data.actual_cost_amount is not None:
            row.actual_cost_amount = data.actual_cost_amount
        if data.actual_cost_currency is not None:
            row.actual_cost_currency = data.actual_cost_currency
        if data.branch_id is not None:
            row.branch_id = data.branch_id
        if data.notes is not None:
            row.notes = data.notes.strip() or None
        if data.updated_by is not None:
            row.updated_by = data.updated_by
        await self._session.flush()
        return _to_result(row)

    async def list_status_history(self, repair_order_id: str) -> list[RepairOrderStatusHistoryResult]:
        r = await self._session.execute(
            select(RepairOrderStatusHistory)
            .where(RepairOrderStatusHistory.repair_order_id == repair_order_id)
            .order_by(RepairOrderStatusHistory.effective_at.desc())
        )
        return [_to_status_result(h) for h in r.scalars().all()]

    async def list_spare_part_usage(
        self, repair_order_id: str
    ) -> list[RepairSparePartUsageResult]:
        r = await self._session.execute(
            select(RepairSparePartUsage).where(
                RepairSparePartUsage.repair_order_id == repair_order_id
            )
        )
        return [_to_usage_result(u) for u in r.scalars().all()]

    async def create_spare_part_usage(
        self, data: RepairSparePartUsageCreate
    ) -> RepairSparePartUsageResult:
        u = RepairSparePartUsage(
            repair_order_id=data.repair_order_id,
            spare_part_id=data.spare_part_id,
            quantity=Decimal(str(data.quantity)),
            unit_cost_amount=data.unit_cost_amount,
            unit_cost_currency=data.unit_cost_currency,
            total_cost_amount=data.total_cost_amount,
            notes=data.notes.strip() if data.notes else None,
        )
        self._session.add(u)
        await self._session.flush()
        return _to_usage_result(u)
