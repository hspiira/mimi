"""Repository interfaces (ports). Protocols only; no concrete infra."""

from __future__ import annotations

from typing import Protocol

from app.application.dtos.supplier import SupplierResult


class ISupplierRepository(Protocol):
    """Protocol for supplier repository."""

    async def get_by_id(self, id: str) -> SupplierResult | None:
        """Return supplier by id or None."""
        ...

    async def list(self) -> list[SupplierResult]:
        """Return all suppliers."""
        ...

    async def create(self, name: str) -> SupplierResult:
        """Create a supplier and return the result."""
        ...
