"""DTOs for tag scheme use cases."""

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class TagSchemeResult:
    """Tag scheme read-model."""

    id: str
    code: str
    name: str
    format_pattern: str | None
    prefix: str | None
    length_min: int | None
    length_max: int | None
    is_active: bool
    created_at: datetime
    updated_at: datetime


@dataclass(frozen=True)
class TagSchemeCreate:
    """Input for creating a tag scheme."""

    code: str
    name: str
    format_pattern: str | None = None
    prefix: str | None = None
    length_min: int | None = None
    length_max: int | None = None
    is_active: bool = True


@dataclass(frozen=True)
class TagSchemeUpdate:
    """Input for updating a tag scheme. Only provided fields are updated."""

    code: str | None = None
    name: str | None = None
    format_pattern: str | None = None
    prefix: str | None = None
    length_min: int | None = None
    length_max: int | None = None
    is_active: bool | None = None
