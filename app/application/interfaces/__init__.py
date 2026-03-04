"""Application interfaces (protocols)."""

from app.application.interfaces.lpo_number_generator import ILpoNumberGenerator
from app.application.interfaces.repositories import (
    IAuditLogRepository,
    IBudgetRepository,
    IBudgetReservationRepository,
    IClaimRepository,
    IDeliveryNoteRepository,
    IDomainEventRepository,
    IInvoiceRepository,
    ILpoRepository,
    IPaymentRepository,
    IPurchaseRequestRepository,
    IQuotationRepository,
    ISupplierRepository,
)

__all__ = [
    "IAuditLogRepository",
    "IDomainEventRepository",
    "IBudgetRepository",
    "IBudgetReservationRepository",
    "IClaimRepository",
    "IDeliveryNoteRepository",
    "IInvoiceRepository",
    "ILpoNumberGenerator",
    "ILpoRepository",
    "IPaymentRepository",
    "IPurchaseRequestRepository",
    "IQuotationRepository",
    "ISupplierRepository",
]
