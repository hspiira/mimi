"""DTOs for cost center use cases."""

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class CostCenterResult:
    """Cost center read-model."""

    id: str
    code: str
    name: str
    description: str | None
    parent_id: str | None
    branch_id: str | None
    is_active: bool
    gl_code: str | None
    created_at: datetime
    updated_at: datetime


@dataclass(frozen=True)
class CostCenterCreate:
    """Input for creating a cost center."""

    code: str
    name: str
    description: str | None = None
    parent_id: str | None = None
    branch_id: str | None = None
    is_active: bool = True
    gl_code: str | None = None


@dataclass(frozen=True)
class CostCenterUpdate:
    """Input for updating a cost center. Only provided fields are updated."""

    code: str | None = None
    name: str | None = None
    description: str | None = None
    parent_id: str | None = None
    branch_id: str | None = None
    is_active: bool | None = None
    gl_code: str | None = None
