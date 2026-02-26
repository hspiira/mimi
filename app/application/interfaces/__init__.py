"""Application interfaces (protocols)."""

from app.application.interfaces.lpo_number_generator import ILpoNumberGenerator
from app.application.interfaces.repositories import (
    ILpoRepository,
    IPurchaseRequestRepository,
    IQuotationRepository,
    ISupplierRepository,
)

__all__ = [
    "ILpoNumberGenerator",
    "ILpoRepository",
    "IPurchaseRequestRepository",
    "IQuotationRepository",
    "ISupplierRepository",
]
