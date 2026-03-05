"""Request/response schemas for spare part API."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class SparePartCreate(BaseModel):
    code: str = Field(..., min_length=1, max_length=64)
    name: str = Field(..., min_length=1, max_length=255)
    unit_of_measure: str = Field(..., max_length=32)
    description: str | None = None
    part_number: str | None = Field(None, max_length=128)
    category_id: str | None = None
    reorder_level: float | None = Field(None, ge=0)
    quantity_on_hand: float = Field(0, ge=0)
    branch_id: str | None = None
    standard_cost_amount: float | None = None
    standard_cost_currency: str | None = Field(None, max_length=3)
    is_active: bool = True


class SparePartUpdate(BaseModel):
    code: str | None = Field(None, max_length=64)
    name: str | None = Field(None, max_length=255)
    unit_of_measure: str | None = Field(None, max_length=32)
    description: str | None = None
    part_number: str | None = None
    category_id: str | None = None
    reorder_level: float | None = Field(None, ge=0)
    quantity_on_hand: float | None = Field(None, ge=0)
    branch_id: str | None = None
    standard_cost_amount: float | None = None
    standard_cost_currency: str | None = None
    is_active: bool | None = None


class SparePartResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    code: str
    name: str
    description: str | None
    part_number: str | None
    category_id: str | None
    unit_of_measure: str
    reorder_level: float | None
    quantity_on_hand: float
    branch_id: str | None
    standard_cost_amount: float | None
    standard_cost_currency: str | None
    is_active: bool
    created_at: datetime
    updated_at: datetime
