"""DTOs for supplier use cases."""

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class SupplierResult:
    """Supplier read-model (result of get_by_id, list, create)."""

    id: str
    name: str
    created_at: datetime
    updated_at: datetime
