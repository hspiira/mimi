"""DTOs for purchase request use cases."""

from dataclasses import dataclass
from datetime import datetime

from app.domain.enums import PurchaseRequestStatus


@dataclass(frozen=True)
class PurchaseRequestResult:
    """Purchase request read-model."""

    id: str
    status: PurchaseRequestStatus
    requester_ref: str
    description: str
    created_at: datetime
    updated_at: datetime


@dataclass(frozen=True)
class PurchaseRequestCreate:
    """Input for creating a purchase request."""

    requester_ref: str
    description: str
