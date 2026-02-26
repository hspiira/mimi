"""Application interfaces (protocols)."""

from app.application.interfaces.lpo_number_generator import ILpoNumberGenerator
from app.application.interfaces.repositories import (
    IDeliveryNoteRepository,
    IInvoiceRepository,
    ILpoRepository,
    IPaymentRepository,
    IPurchaseRequestRepository,
    IQuotationRepository,
    ISupplierRepository,
)

__all__ = [
    "IDeliveryNoteRepository",
    "IInvoiceRepository",
    "ILpoNumberGenerator",
    "ILpoRepository",
    "IPaymentRepository",
    "IPurchaseRequestRepository",
    "IQuotationRepository",
    "ISupplierRepository",
]
