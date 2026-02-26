"""DTOs for quotation use cases."""

from dataclasses import dataclass
from datetime import datetime

from app.domain.enums import QuotationStatus


@dataclass(frozen=True)
class QuotationResult:
    """Quotation read-model."""

    id: str
    purchase_request_id: str
    supplier_id: str
    amount_minor: int
    currency: str
    status: QuotationStatus
    created_at: datetime
    updated_at: datetime


@dataclass(frozen=True)
class QuotationCreate:
    """Input for creating a quotation."""

    purchase_request_id: str
    supplier_id: str
    amount_minor: int
    currency: str
