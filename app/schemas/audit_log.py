"""Request/response schemas for audit log API."""

from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict


class AuditLogEntryResponse(BaseModel):
    """Response body for an audit log entry."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    entity_type: str
    entity_id: str
    action: str
    actor: str
    created_at: datetime
    details: dict[str, Any] | None


class RecordAuditEventRequest(BaseModel):
    """Request body for recording an audit event (optional; can use query/body)."""

    entity_type: str
    entity_id: str
    action: str
    actor: str
    details: dict[str, Any] | None = None
