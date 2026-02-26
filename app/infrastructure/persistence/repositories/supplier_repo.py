"""Supplier repository implementation."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.supplier import SupplierResult
from app.infrastructure.persistence.models.supplier import Supplier


def _to_result(s: Supplier) -> SupplierResult:
    """Map ORM to DTO."""
    return SupplierResult(
        id=s.id,
        name=s.name,
        created_at=s.created_at,
        updated_at=s.updated_at,
    )


class SupplierRepository:
    """Implements ISupplierRepository. Returns DTOs."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, id: str) -> SupplierResult | None:
        """Return supplier by id or None."""
        result = await self._session.execute(select(Supplier).where(Supplier.id == id))
        row = result.scalar_one_or_none()
        return _to_result(row) if row else None

    async def list(self) -> list[SupplierResult]:
        """Return all suppliers."""
        result = await self._session.execute(select(Supplier).order_by(Supplier.name))
        rows = result.scalars().all()
        return [_to_result(s) for s in rows]

    async def create(self, name: str) -> SupplierResult:
        """Create a supplier and return the result."""
        supplier = Supplier(name=name)
        self._session.add(supplier)
        await self._session.flush()
        return _to_result(supplier)
