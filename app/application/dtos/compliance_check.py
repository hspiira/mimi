"""DTOs for compliance check use cases."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Any


@dataclass(frozen=True)
class ComplianceCheckResult:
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


@dataclass(frozen=True)
class ComplianceCheckCreate:
    check_type: str
    check_name: str
    entity_type: str | None = None
    entity_id: str | None = None
    result: str = "PASS"
    details: dict[str, Any] | None = None
    created_by: str | None = None
