"""DTOs for asset use cases."""

from dataclasses import dataclass
from datetime import date, datetime


@dataclass(frozen=True)
class AssetDepreciationScheduleResult:
    """Single depreciation schedule entry."""

    id: str
    asset_id: str
    period_start: date
    period_end: date
    opening_book_value: float
    depreciation_amount: float
    closing_book_value: float
    currency: str
    method: str
    useful_life_years: float | None
    posted_to_gl: bool
    gl_journal_ref: str | None
    created_at: datetime
    created_by: str | None


@dataclass(frozen=True)
class AssetValuationHistoryResult:
    """Single valuation history entry."""

    id: str
    asset_id: str
    as_at_date: date
    book_value_amount: float
    currency: str
    valuation_type: str
    reason: str | None
    created_at: datetime
    created_by: str | None


@dataclass(frozen=True)
class AssetStatusHistoryResult:
    """Single status history entry."""

    id: str
    asset_id: str
    from_status: str | None
    to_status: str
    effective_at: datetime
    reason_code: str | None
    reason_notes: str | None
    changed_by: str | None


@dataclass(frozen=True)
class AssetAssignmentHistoryResult:
    """Single assignment history entry."""

    id: str
    asset_id: str
    assignment_type: str
    user_id: str | None
    branch_id: str | None
    cost_center_id: str | None
    assigned_at: datetime
    unassigned_at: datetime | None
    assigned_by: str | None
    notes: str | None


@dataclass(frozen=True)
class AssetResult:
    """Asset read-model."""

    id: str
    asset_number: str
    secondary_tag: str | None
    serial_number: str | None
    category_id: str
    name: str
    description: str | None
    model: str | None
    manufacturer: str | None
    status: str
    condition: str | None
    tag_scheme_id: str | None
    lpo_id: str | None
    supplier_id: str | None
    purchase_price_amount: float | None
    purchase_price_currency: str | None
    purchase_date: datetime | None
    received_date: datetime | None
    commissioned_at: datetime | None
    retired_at: datetime | None
    disposed_at: datetime | None
    disposal_method: str | None
    disposal_reference: str | None
    current_book_value_amount: float | None
    current_book_value_currency: str | None
    last_valuation_at: datetime | None
    branch_id: str | None
    cost_center_id: str | None
    custodian_user_id: str | None
    accountable_user_id: str | None
    owning_branch_id: str | None
    parent_asset_id: str | None
    is_component: bool
    notes: str | None
    soft_deleted_at: datetime | None
    created_at: datetime
    updated_at: datetime


@dataclass(frozen=True)
class AssetCreate:
    """Input for creating an asset."""

    asset_number: str
    category_id: str
    name: str
    secondary_tag: str | None = None
    serial_number: str | None = None
    description: str | None = None
    model: str | None = None
    manufacturer: str | None = None
    status: str = "draft"
    condition: str | None = None
    tag_scheme_id: str | None = None
    lpo_id: str | None = None
    supplier_id: str | None = None
    purchase_price_amount: float | None = None
    purchase_price_currency: str | None = None
    purchase_date: datetime | None = None
    received_date: datetime | None = None
    commissioned_at: datetime | None = None
    retired_at: datetime | None = None
    disposed_at: datetime | None = None
    disposal_method: str | None = None
    disposal_reference: str | None = None
    current_book_value_amount: float | None = None
    current_book_value_currency: str | None = None
    last_valuation_at: datetime | None = None
    branch_id: str | None = None
    cost_center_id: str | None = None
    custodian_user_id: str | None = None
    accountable_user_id: str | None = None
    owning_branch_id: str | None = None
    parent_asset_id: str | None = None
    is_component: bool = False
    notes: str | None = None


@dataclass(frozen=True)
class AssetUpdate:
    """Input for updating an asset. Only provided fields are updated."""

    asset_number: str | None = None
    secondary_tag: str | None = None
    serial_number: str | None = None
    category_id: str | None = None
    name: str | None = None
    description: str | None = None
    model: str | None = None
    manufacturer: str | None = None
    status: str | None = None
    condition: str | None = None
    tag_scheme_id: str | None = None
    lpo_id: str | None = None
    supplier_id: str | None = None
    purchase_price_amount: float | None = None
    purchase_price_currency: str | None = None
    purchase_date: datetime | None = None
    received_date: datetime | None = None
    commissioned_at: datetime | None = None
    retired_at: datetime | None = None
    disposed_at: datetime | None = None
    disposal_method: str | None = None
    disposal_reference: str | None = None
    current_book_value_amount: float | None = None
    current_book_value_currency: str | None = None
    last_valuation_at: datetime | None = None
    branch_id: str | None = None
    cost_center_id: str | None = None
    custodian_user_id: str | None = None
    accountable_user_id: str | None = None
    owning_branch_id: str | None = None
    parent_asset_id: str | None = None
    is_component: bool | None = None
    notes: str | None = None


@dataclass(frozen=True)
class AssetDepreciationScheduleCreate:
    """Input for creating a depreciation schedule row."""

    asset_id: str
    period_start: date
    period_end: date
    opening_book_value: float
    depreciation_amount: float
    closing_book_value: float
    currency: str
    method: str
    useful_life_years: float | None = None
    posted_to_gl: bool = False
    gl_journal_ref: str | None = None
    created_by: str | None = None


@dataclass(frozen=True)
class AssetValuationHistoryCreate:
    """Input for creating a valuation history entry."""

    asset_id: str
    as_at_date: date
    book_value_amount: float
    currency: str
    valuation_type: str
    reason: str | None = None
    created_by: str | None = None
