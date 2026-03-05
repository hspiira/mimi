"""Budget consumption repository implementation."""

from __future__ import annotations

from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.budget import (
    BudgetConsumptionCreate,
    BudgetConsumptionResult,
)
from app.infrastructure.persistence.models.budget_consumption import (
    BudgetConsumption,
)


def _to_result(bc: BudgetConsumption) -> BudgetConsumptionResult:
    return BudgetConsumptionResult(
        id=bc.id,
        budget_id=bc.budget_id,
        consumable_type=bc.consumable_type,
        consumable_id=bc.consumable_id,
        amount=Decimal(str(bc.amount)),
        currency=bc.currency,
        consumed_at=bc.consumed_at,
        description=bc.description,
        created_at=bc.created_at,
        created_by=bc.created_by,
    )


class BudgetConsumptionRepository:
    """Implements IBudgetConsumptionRepository."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def list_by_budget_id(
        self, budget_id: str
    ) -> list[BudgetConsumptionResult]:
        result = await self._session.execute(
            select(BudgetConsumption)
            .where(BudgetConsumption.budget_id == budget_id)
            .order_by(BudgetConsumption.consumed_at.desc())
        )
        return [_to_result(r) for r in result.scalars().all()]

    async def create(
        self, data: BudgetConsumptionCreate
    ) -> BudgetConsumptionResult:
        bc = BudgetConsumption(
            budget_id=data.budget_id,
            consumable_type=data.consumable_type.strip(),
            consumable_id=data.consumable_id,
            amount=float(data.amount),
            currency=data.currency.strip(),
            description=data.description.strip() if data.description else None,
            created_by=data.created_by,
        )
        self._session.add(bc)
        await self._session.flush()
        return _to_result(bc)
