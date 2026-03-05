"""DTOs for claim use cases."""

from dataclasses import dataclass
from datetime import datetime

from app.domain.enums import ClaimStatus


@dataclass(frozen=True)
class ClaimResult:
    """Claim read-model."""

    id: str
    lpo_id: str
    reference_number: str
    description: str
    status: ClaimStatus
    created_at: datetime
    updated_at: datetime


@dataclass(frozen=True)
class ClaimCreate:
    """Input for creating a claim."""

    lpo_id: str
    reference_number: str
    description: str = ""
