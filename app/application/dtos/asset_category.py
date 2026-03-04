"""DTOs for asset category use cases."""

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class AssetCategoryResult:
    """Asset category read-model."""

    id: str
    code: str
    name: str
    description: str | None
    parent_id: str | None
    asset_type: str
    is_taggable: bool
    requires_serial: bool
    default_depreciation_method: str | None
    default_useful_life_years: float | None
    created_at: datetime
    updated_at: datetime


@dataclass(frozen=True)
class AssetCategoryCreate:
    """Input for creating an asset category."""

    code: str
    name: str
    asset_type: str
    description: str | None = None
    parent_id: str | None = None
    is_taggable: bool = True
    requires_serial: bool = False
    default_depreciation_method: str | None = None
    default_useful_life_years: float | None = None


@dataclass(frozen=True)
class AssetCategoryUpdate:
    """Input for updating an asset category. Only provided fields are updated."""

    code: str | None = None
    name: str | None = None
    description: str | None = None
    parent_id: str | None = None
    asset_type: str | None = None
    is_taggable: bool | None = None
    requires_serial: bool | None = None
    default_depreciation_method: str | None = None
    default_useful_life_years: float | None = None
