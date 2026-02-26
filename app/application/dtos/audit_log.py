"""DTOs for audit log."""

from dataclasses import dataclass
from datetime import datetime
from typing import Any


@dataclass(frozen=True)
class AuditLogEntry:
    """Single audit log entry (append-only)."""

    id: str
    entity_type: str
    entity_id: str
    action: str
    actor: str
    created_at: datetime
    details: dict[str, Any] | None
