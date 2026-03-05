"""Request/response schemas for compliance check API."""

from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict


class ComplianceCheckCreate(BaseModel):
    check_type: str
    check_name: str
    entity_type: str | None = None
    entity_id: str | None = None
    result: str = "PASS"
    details: dict[str, Any] | None = None


class ComplianceCheckResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    check_type: str
    check_name: str
    entity_type: str | None
    entity_id: str | None
    performed_at: datetime
    result: str
    details: dict[str, Any] | None
    created_by: str | None
    created_at: datetime
