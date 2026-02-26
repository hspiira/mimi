"""Budget and budget reservation repository implementation."""

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.budget import (
    BudgetCreate,
    BudgetReservationCreate,
    BudgetReservationResult,
    BudgetResult,
)
from app.domain.enums import BudgetStatus
from app.infrastructure.persistence.models.budget import Budget, BudgetReservation


def _to_result(b: Budget) -> BudgetResult:
    """Map ORM to DTO."""
    return BudgetResult(
        id=b.id,
        name=b.name,
        amount_minor=b.amount_minor,
        currency=b.currency,
        status=BudgetStatus(b.status),
        created_at=b.created_at,
        updated_at=b.updated_at,
    )


def _reservation_to_result(r: BudgetReservation) -> BudgetReservationResult:
    """Map ORM to DTO."""
    return BudgetReservationResult(
        id=r.id,
        budget_id=r.budget_id,
        lpo_id=r.lpo_id,
        amount_minor=r.amount_minor,
        created_at=r.created_at,
        updated_at=r.updated_at,
    )


class BudgetRepository:
    """Implements IBudgetRepository."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, id: str) -> BudgetResult | None:
        """Return budget by id or None."""
        result = await self._session.execute(select(Budget).where(Budget.id == id))
        row = result.scalar_one_or_none()
        return _to_result(row) if row else None

    async def list(self) -> list[BudgetResult]:
        """Return all budgets."""
        result = await self._session.execute(
            select(Budget).order_by(Budget.created_at.desc())
        )
        rows = result.scalars().all()
        return [_to_result(b) for b in rows]

    async def create(self, data: BudgetCreate) -> BudgetResult:
        """Create a budget (status ACTIVE)."""
        b = Budget(
            name=data.name,
            amount_minor=data.amount_minor,
            currency=data.currency,
            status=BudgetStatus.ACTIVE.value,
        )
        self._session.add(b)
        await self._session.flush()
        return _to_result(b)


class BudgetReservationRepository:
    """Implements IBudgetReservationRepository."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, id: str) -> BudgetReservationResult | None:
        """Return reservation by id or None."""
        result = await self._session.execute(
            select(BudgetReservation).where(BudgetReservation.id == id)
        )
        row = result.scalar_one_or_none()
        return _reservation_to_result(row) if row else None

    async def list_by_budget_id(self, budget_id: str) -> list[BudgetReservationResult]:
        """Return all reservations for a budget."""
        result = await self._session.execute(
            select(BudgetReservation)
            .where(BudgetReservation.budget_id == budget_id)
            .order_by(BudgetReservation.created_at.desc())
        )
        rows = result.scalars().all()
        return [_reservation_to_result(r) for r in rows]

    async def create(self, data: BudgetReservationCreate) -> BudgetReservationResult:
        """Create a budget reservation."""
        r = BudgetReservation(
            budget_id=data.budget_id,
            lpo_id=data.lpo_id,
            amount_minor=data.amount_minor,
        )
        self._session.add(r)
        await self._session.flush()
        return _reservation_to_result(r)

    async def sum_amount_by_budget_id(self, budget_id: str) -> int:
        """Return total reserved amount (minor units) for a budget."""
        result = await self._session.execute(
            select(func.coalesce(func.sum(BudgetReservation.amount_minor), 0)).where(
                BudgetReservation.budget_id == budget_id
            )
        )
        value = result.scalar()
        return int(value) if value is not None else 0
