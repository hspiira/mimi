"""Supplier repository implementation."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.dtos.supplier import (
    SupplierCreate,
    SupplierResult,
    SupplierUpdate,
)
from app.domain.enums import SupplierStatus
from app.infrastructure.persistence.models.supplier import Supplier


def _to_result(s: Supplier) -> SupplierResult:
    """Map ORM to DTO."""
    return SupplierResult(
        id=s.id,
        name=s.name,
        status=SupplierStatus(s.status),
        code=s.code,
        contact_email=s.contact_email,
        contact_phone=s.contact_phone,
        address=s.address,
        tax_id=s.tax_id,
        default_currency=s.default_currency,
        notes=s.notes,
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

    async def create(self, data: SupplierCreate) -> SupplierResult:
        """Create a supplier and return the result."""
        supplier = Supplier(
            name=data.name.strip(),
            status=SupplierStatus.ACTIVE.value,
            code=data.code.strip() if data.code else None,
            contact_email=data.contact_email.strip() if data.contact_email else None,
            contact_phone=data.contact_phone.strip() if data.contact_phone else None,
            address=data.address.strip() if data.address else None,
            tax_id=data.tax_id.strip() if data.tax_id else None,
            default_currency=data.default_currency.strip() if data.default_currency else None,
            notes=data.notes.strip() if data.notes else None,
        )
        self._session.add(supplier)
        await self._session.flush()
        return _to_result(supplier)

    async def update(
        self, id: str, data: SupplierUpdate
    ) -> SupplierResult | None:
        """Update supplier by id; return updated result or None if not found."""
        result = await self._session.execute(select(Supplier).where(Supplier.id == id))
        row = result.scalar_one_or_none()
        if row is None:
            return None
        if data.name is not None:
            row.name = data.name.strip()
        if data.status is not None:
            row.status = data.status.value
        if data.code is not None:
            row.code = data.code.strip() or None
        if data.contact_email is not None:
            row.contact_email = data.contact_email.strip() or None
        if data.contact_phone is not None:
            row.contact_phone = data.contact_phone.strip() or None
        if data.address is not None:
            row.address = data.address.strip() or None
        if data.tax_id is not None:
            row.tax_id = data.tax_id.strip() or None
        if data.default_currency is not None:
            row.default_currency = data.default_currency.strip() or None
        if data.notes is not None:
            row.notes = data.notes.strip() or None
        await self._session.flush()
        return _to_result(row)
