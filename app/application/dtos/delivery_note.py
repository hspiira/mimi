"""DTOs for delivery note use cases."""

from dataclasses import dataclass
from datetime import datetime

from app.domain.enums import DeliveryNoteStatus


@dataclass(frozen=True)
class DeliveryNoteResult:
    """Delivery note read-model."""

    id: str
    lpo_id: str
    amount_minor: int
    currency: str
    status: DeliveryNoteStatus
    delivered_at: datetime | None
    created_at: datetime
    updated_at: datetime


@dataclass(frozen=True)
class DeliveryNoteCreate:
    """Input for creating a delivery note."""

    lpo_id: str
    amount_minor: int
    currency: str
