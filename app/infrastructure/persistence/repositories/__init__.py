"""Persistence repositories."""

from app.infrastructure.persistence.repositories.purchase_request_repo import (
    PurchaseRequestRepository,
)
from app.infrastructure.persistence.repositories.supplier_repo import SupplierRepository

__all__ = ["PurchaseRequestRepository", "SupplierRepository"]
