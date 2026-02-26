"""Application DTOs."""

from app.application.dtos.delivery_note import DeliveryNoteCreate, DeliveryNoteResult
from app.application.dtos.invoice import InvoiceCreate, InvoiceResult
from app.application.dtos.lpo import IssueLpoInput, LpoResult
from app.application.dtos.payment import PaymentCreate, PaymentResult
from app.application.dtos.purchase_request import (
    PurchaseRequestCreate,
    PurchaseRequestResult,
)
from app.application.dtos.quotation import QuotationCreate, QuotationResult
from app.application.dtos.supplier import SupplierResult

__all__ = [
    "DeliveryNoteCreate",
    "DeliveryNoteResult",
    "InvoiceCreate",
    "InvoiceResult",
    "IssueLpoInput",
    "LpoResult",
    "PaymentCreate",
    "PaymentResult",
    "PurchaseRequestCreate",
    "PurchaseRequestResult",
    "QuotationCreate",
    "QuotationResult",
    "SupplierResult",
]
