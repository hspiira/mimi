"""DTOs for LPO use cases."""

from dataclasses import dataclass
from datetime import datetime

from app.domain.enums import LpoStatus


@dataclass(frozen=True)
class LpoResult:
    """LPO read-model."""

    id: str
    lpo_number: str
    quotation_id: str
    purchase_request_id: str
    supplier_id: str
    amount_minor: int
    currency: str
    status: LpoStatus
    issued_at: datetime | None
    created_at: datetime
    updated_at: datetime


@dataclass(frozen=True)
class IssueLpoInput:
    """Input for issuing an LPO."""

    quotation_id: str
