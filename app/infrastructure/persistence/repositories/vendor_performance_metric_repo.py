"""Vendor performance metric repository implementation."""

from __future__ import annotations

from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.vendor_contract import (
    VendorPerformanceMetricCreate,
    VendorPerformanceMetricResult,
)
from app.infrastructure.persistence.models.vendor_performance_metric import (
    VendorPerformanceMetric,
)


def _to_result(m: VendorPerformanceMetric) -> VendorPerformanceMetricResult:
    return VendorPerformanceMetricResult(
        id=m.id,
        vendor_id=m.vendor_id,
        metric_type=m.metric_type,
        period_start=m.period_start,
        period_end=m.period_end,
        value=(
            Decimal(str(m.value)) if m.value is not None else None
        ),
        count_met=m.count_met,
        count_total=m.count_total,
        created_at=m.created_at,
    )


class VendorPerformanceMetricRepository:
    """Implements IVendorPerformanceMetricRepository."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def list_by_vendor_id(
        self, vendor_id: str
    ) -> list[VendorPerformanceMetricResult]:
        result = await self._session.execute(
            select(VendorPerformanceMetric)
            .where(VendorPerformanceMetric.vendor_id == vendor_id)
            .order_by(VendorPerformanceMetric.period_end.desc())
        )
        return [_to_result(m) for m in result.scalars().all()]

    async def create(
        self, data: VendorPerformanceMetricCreate
    ) -> VendorPerformanceMetricResult:
        m = VendorPerformanceMetric(
            vendor_id=data.vendor_id,
            metric_type=data.metric_type.strip(),
            period_start=data.period_start,
            period_end=data.period_end,
            value=float(data.value) if data.value is not None else None,
            count_met=data.count_met,
            count_total=data.count_total,
        )
        self._session.add(m)
        await self._session.flush()
        return _to_result(m)
