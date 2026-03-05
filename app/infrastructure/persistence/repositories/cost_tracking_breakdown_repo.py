"""Cost tracking breakdown repository implementation."""

from __future__ import annotations

from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.budget import (
    CostTrackingBreakdownCreate,
    CostTrackingBreakdownResult,
)
from app.infrastructure.persistence.models.cost_tracking_breakdown import (
    CostTrackingBreakdown,
)


def _to_result(ctb: CostTrackingBreakdown) -> CostTrackingBreakdownResult:
    return CostTrackingBreakdownResult(
        id=ctb.id,
        asset_id=ctb.asset_id,
        purchase_order_line_id=ctb.purchase_order_line_id,
        cost_type=ctb.cost_type,
        amount=Decimal(str(ctb.amount)),
        currency=ctb.currency,
        created_at=ctb.created_at,
        created_by=ctb.created_by,
    )


class CostTrackingBreakdownRepository:
    """Implements ICostTrackingBreakdownRepository."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def list_by_asset_id(
        self, asset_id: str
    ) -> list[CostTrackingBreakdownResult]:
        result = await self._session.execute(
            select(CostTrackingBreakdown)
            .where(CostTrackingBreakdown.asset_id == asset_id)
            .order_by(CostTrackingBreakdown.created_at.desc())
        )
        return [_to_result(r) for r in result.scalars().all()]

    async def list_by_purchase_order_line_id(
        self, purchase_order_line_id: str
    ) -> list[CostTrackingBreakdownResult]:
        result = await self._session.execute(
            select(CostTrackingBreakdown)
            .where(
                CostTrackingBreakdown.purchase_order_line_id
                == purchase_order_line_id
            )
            .order_by(CostTrackingBreakdown.created_at.desc())
        )
        return [_to_result(r) for r in result.scalars().all()]

    async def create(
        self, data: CostTrackingBreakdownCreate
    ) -> CostTrackingBreakdownResult:
        ctb = CostTrackingBreakdown(
            asset_id=data.asset_id,
            purchase_order_line_id=data.purchase_order_line_id,
            cost_type=data.cost_type.strip(),
            amount=float(data.amount),
            currency=data.currency.strip(),
            created_by=data.created_by,
        )
        self._session.add(ctb)
        await self._session.flush()
        return _to_result(ctb)
