"""Request/response schemas for asset API."""

from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field


class AssetDepreciationScheduleResponse(BaseModel):
    """Response for a single depreciation schedule entry."""

    model_config = ConfigDict(from_attributes=True)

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


class AssetValuationHistoryResponse(BaseModel):
    """Response for a single valuation history entry."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    asset_id: str
    as_at_date: date
    book_value_amount: float
    currency: str
    valuation_type: str
    reason: str | None
    created_at: datetime
    created_by: str | None


class AssetDepreciationScheduleCreateRequest(BaseModel):
    """Request body for creating a depreciation schedule row."""

    period_start: date
    period_end: date
    opening_book_value: float = Field(..., ge=0)
    depreciation_amount: float = Field(..., ge=0)
    closing_book_value: float = Field(..., ge=0)
    currency: str = Field(..., min_length=1, max_length=3)
    method: str = Field(..., max_length=32)
    useful_life_years: float | None = Field(None, ge=0)
    posted_to_gl: bool = False
    gl_journal_ref: str | None = Field(None, max_length=128)
    created_by: str | None = Field(None, max_length=255)


class AssetValuationHistoryCreateRequest(BaseModel):
    """Request body for creating a valuation history entry."""

    as_at_date: date
    book_value_amount: float = Field(..., ge=0)
    currency: str = Field(..., min_length=1, max_length=3)
    valuation_type: str = Field(..., max_length=32)
    reason: str | None = None
    created_by: str | None = Field(None, max_length=255)


class AssetStatusHistoryResponse(BaseModel):
    """Response for a single status history entry."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    asset_id: str
    from_status: str | None
    to_status: str
    effective_at: datetime
    reason_code: str | None
    reason_notes: str | None
    changed_by: str | None


class AssetAssignmentHistoryResponse(BaseModel):
    """Response for a single assignment history entry."""

    model_config = ConfigDict(from_attributes=True)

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


class AssetCreate(BaseModel):
    """Request body for creating an asset."""

    asset_number: str = Field(..., min_length=1, max_length=64)
    category_id: str = Field(..., min_length=1)
    name: str = Field(..., min_length=1, max_length=255)
    secondary_tag: str | None = Field(None, max_length=64)
    serial_number: str | None = Field(None, max_length=128)
    description: str | None = None
    model: str | None = Field(None, max_length=255)
    manufacturer: str | None = Field(None, max_length=255)
    status: str = Field("draft", max_length=32)
    condition: str | None = Field(None, max_length=32)
    tag_scheme_id: str | None = None
    lpo_id: str | None = None
    supplier_id: str | None = None
    purchase_price_amount: float | None = None
    purchase_price_currency: str | None = Field(None, max_length=3)
    purchase_date: datetime | None = None
    received_date: datetime | None = None
    commissioned_at: datetime | None = None
    retired_at: datetime | None = None
    disposed_at: datetime | None = None
    disposal_method: str | None = Field(None, max_length=32)
    disposal_reference: str | None = Field(None, max_length=128)
    current_book_value_amount: float | None = None
    current_book_value_currency: str | None = Field(None, max_length=3)
    last_valuation_at: datetime | None = None
    branch_id: str | None = None
    cost_center_id: str | None = None
    custodian_user_id: str | None = None
    accountable_user_id: str | None = None
    owning_branch_id: str | None = None
    parent_asset_id: str | None = None
    is_component: bool = False
    notes: str | None = None


class AssetUpdate(BaseModel):
    """Request body for partial update. Only provided fields are updated."""

    asset_number: str | None = Field(None, min_length=1, max_length=64)
    secondary_tag: str | None = Field(None, max_length=64)
    serial_number: str | None = Field(None, max_length=128)
    category_id: str | None = None
    name: str | None = Field(None, min_length=1, max_length=255)
    description: str | None = None
    model: str | None = Field(None, max_length=255)
    manufacturer: str | None = Field(None, max_length=255)
    status: str | None = Field(None, max_length=32)
    condition: str | None = Field(None, max_length=32)
    tag_scheme_id: str | None = None
    lpo_id: str | None = None
    supplier_id: str | None = None
    purchase_price_amount: float | None = None
    purchase_price_currency: str | None = Field(None, max_length=3)
    purchase_date: datetime | None = None
    received_date: datetime | None = None
    commissioned_at: datetime | None = None
    retired_at: datetime | None = None
    disposed_at: datetime | None = None
    disposal_method: str | None = Field(None, max_length=32)
    disposal_reference: str | None = Field(None, max_length=128)
    current_book_value_amount: float | None = None
    current_book_value_currency: str | None = Field(None, max_length=3)
    last_valuation_at: datetime | None = None
    branch_id: str | None = None
    cost_center_id: str | None = None
    custodian_user_id: str | None = None
    accountable_user_id: str | None = None
    owning_branch_id: str | None = None
    parent_asset_id: str | None = None
    is_component: bool | None = None
    notes: str | None = None


class AssetResponse(BaseModel):
    """Response body for an asset."""

    model_config = ConfigDict(from_attributes=True)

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
