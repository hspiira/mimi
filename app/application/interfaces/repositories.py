"""Repository interfaces (ports). Protocols only; no concrete infra."""

from __future__ import annotations

from typing import Protocol

from app.application.dtos.lpo import LpoResult
from app.application.dtos.purchase_request import PurchaseRequestCreate, PurchaseRequestResult
from app.application.dtos.quotation import QuotationCreate, QuotationResult
from app.application.dtos.supplier import SupplierResult
from app.domain.enums import PurchaseRequestStatus, QuotationStatus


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


class IPurchaseRequestRepository(Protocol):
    """Protocol for purchase request repository."""

    async def get_by_id(self, id: str) -> PurchaseRequestResult | None:
        """Return purchase request by id or None."""
        ...

    async def list(self) -> list[PurchaseRequestResult]:
        """Return all purchase requests."""
        ...

    async def create(self, data: PurchaseRequestCreate) -> PurchaseRequestResult:
        """Create a purchase request (DRAFT)."""
        ...

    async def update_status(self, id: str, new_status: PurchaseRequestStatus) -> PurchaseRequestResult | None:
        """Update status; return updated result or None if not found."""
        ...


class IQuotationRepository(Protocol):
    """Protocol for quotation repository."""

    async def get_by_id(self, id: str) -> QuotationResult | None:
        """Return quotation by id or None."""
        ...

    async def list_by_purchase_request_id(self, purchase_request_id: str) -> list[QuotationResult]:
        """Return all quotations for a purchase request."""
        ...

    async def create(self, data: QuotationCreate) -> QuotationResult:
        """Create a quotation (PENDING)."""
        ...

    async def update_status(self, id: str, new_status: QuotationStatus) -> QuotationResult | None:
        """Update status; return updated result or None if not found."""
        ...

    async def count_accepted_by_purchase_request_id(self, purchase_request_id: str) -> int:
        """Return count of accepted quotations for a purchase request."""
        ...


class ILpoRepository(Protocol):
    """Protocol for LPO repository."""

    async def get_by_id(self, id: str) -> LpoResult | None:
        """Return LPO by id or None."""
        ...

    async def list(self) -> list[LpoResult]:
        """Return all LPOs."""
        ...

    async def create(
        self,
        lpo_number: str,
        quotation_id: str,
        purchase_request_id: str,
        supplier_id: str,
        amount_minor: int,
        currency: str,
    ) -> LpoResult:
        """Create an LPO (issued)."""
        ...
