"""DTOs for spare part use cases."""

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class SparePartResult:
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


@dataclass(frozen=True)
class SparePartCreate:
    code: str
    name: str
    unit_of_measure: str
    description: str | None = None
    part_number: str | None = None
    category_id: str | None = None
    reorder_level: float | None = None
    quantity_on_hand: float = 0
    branch_id: str | None = None
    standard_cost_amount: float | None = None
    standard_cost_currency: str | None = None
    is_active: bool = True


@dataclass(frozen=True)
class SparePartUpdate:
    code: str | None = None
    name: str | None = None
    description: str | None = None
    part_number: str | None = None
    category_id: str | None = None
    unit_of_measure: str | None = None
    reorder_level: float | None = None
    quantity_on_hand: float | None = None
    branch_id: str | None = None
    standard_cost_amount: float | None = None
    standard_cost_currency: str | None = None
    is_active: bool | None = None
