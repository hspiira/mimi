"""DTOs for branch use cases."""

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class BranchResult:
    """Branch read-model."""

    id: str
    code: str
    name: str
    short_name: str | None
    address_line_1: str | None
    address_line_2: str | None
    city: str | None
    state_region: str | None
    postal_code: str | None
    country_iso: str | None
    timezone: str | None
    is_active: bool
    cost_center_code: str | None
    gl_location_code: str | None
    created_at: datetime
    updated_at: datetime


@dataclass(frozen=True)
class BranchCreate:
    """Input for creating a branch."""

    code: str
    name: str
    short_name: str | None = None
    address_line_1: str | None = None
    address_line_2: str | None = None
    city: str | None = None
    state_region: str | None = None
    postal_code: str | None = None
    country_iso: str | None = None
    timezone: str | None = None
    is_active: bool = True
    cost_center_code: str | None = None
    gl_location_code: str | None = None


@dataclass(frozen=True)
class BranchUpdate:
    """Input for updating a branch. Only provided fields are updated."""

    code: str | None = None
    name: str | None = None
    short_name: str | None = None
    address_line_1: str | None = None
    address_line_2: str | None = None
    city: str | None = None
    state_region: str | None = None
    postal_code: str | None = None
    country_iso: str | None = None
    timezone: str | None = None
    is_active: bool | None = None
    cost_center_code: str | None = None
    gl_location_code: str | None = None
