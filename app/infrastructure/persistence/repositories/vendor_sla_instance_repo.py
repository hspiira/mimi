"""Vendor SLA instance repository implementation."""

from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.vendor_contract import (
    VendorSLAInstanceCreate,
    VendorSLAInstanceResult,
)
from app.infrastructure.persistence.models.vendor_sla_instance import (
    VendorSLAInstance,
)


def _to_result(i: VendorSLAInstance) -> VendorSLAInstanceResult:
    return VendorSLAInstanceResult(
        id=i.id,
        vendor_sla_id=i.vendor_sla_id,
        repair_order_id=i.repair_order_id,
        started_at=i.started_at,
        due_at=i.due_at,
        completed_at=i.completed_at,
        status=i.status,
        created_at=i.created_at,
    )


class VendorSLAInstanceRepository:
    """Implements IVendorSLAInstanceRepository."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def list_by_sla_id(
        self, vendor_sla_id: str
    ) -> list[VendorSLAInstanceResult]:
        result = await self._session.execute(
            select(VendorSLAInstance)
            .where(VendorSLAInstance.vendor_sla_id == vendor_sla_id)
            .order_by(VendorSLAInstance.started_at.desc())
        )
        return [_to_result(i) for i in result.scalars().all()]

    async def create(
        self, data: VendorSLAInstanceCreate
    ) -> VendorSLAInstanceResult:
        i = VendorSLAInstance(
            vendor_sla_id=data.vendor_sla_id,
            repair_order_id=data.repair_order_id,
            due_at=data.due_at,
            status=data.status,
        )
        self._session.add(i)
        await self._session.flush()
        return _to_result(i)
