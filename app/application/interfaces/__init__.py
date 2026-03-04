"""Application interfaces (protocols)."""

from app.application.interfaces.azure_oauth import IAzureOAuthClient
from app.application.interfaces.lpo_number_generator import ILpoNumberGenerator
from app.application.interfaces.password_hasher import IPasswordHasher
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
    IUserRepository,
)
from app.application.interfaces.session_store import ISessionStore

__all__ = [
    "IAuditLogRepository",
    "IAzureOAuthClient",
    "IDomainEventRepository",
    "IBudgetRepository",
    "IBudgetReservationRepository",
    "IClaimRepository",
    "IDeliveryNoteRepository",
    "IInvoiceRepository",
    "ILpoNumberGenerator",
    "ILpoRepository",
    "IPaymentRepository",
    "IPasswordHasher",
    "IPurchaseRequestRepository",
    "IQuotationRepository",
    "ISessionStore",
    "ISupplierRepository",
    "IUserRepository",
]
