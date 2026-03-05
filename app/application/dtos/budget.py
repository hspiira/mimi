"""DTOs for budget use cases."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal

from app.domain.enums import BudgetStatus


@dataclass(frozen=True)
class BudgetResult:
    """Budget read-model."""

    id: str
    name: str
    amount_minor: int
    currency: str
    status: BudgetStatus
    created_at: datetime
    updated_at: datetime


@dataclass(frozen=True)
class BudgetCreate:
    """Input for creating a budget."""

    name: str
    amount_minor: int
    currency: str


@dataclass(frozen=True)
class BudgetReservationResult:
    """Budget reservation read-model."""

    id: str
    budget_id: str
    lpo_id: str
    amount_minor: int
    created_at: datetime
    updated_at: datetime


@dataclass(frozen=True)
class BudgetReservationCreate:
    """Input for creating a budget reservation."""

    budget_id: str
    lpo_id: str
    amount_minor: int


# ----- BudgetConsumption -----


@dataclass(frozen=True)
class BudgetConsumptionResult:
    id: str
    budget_id: str
    consumable_type: str
    consumable_id: str
    amount: Decimal
    currency: str
    consumed_at: datetime
    description: str | None
    created_at: datetime
    created_by: str | None


@dataclass(frozen=True)
class BudgetConsumptionCreate:
    budget_id: str
    consumable_type: str
    consumable_id: str
    amount: Decimal
    currency: str
    description: str | None = None
    created_by: str | None = None


# ----- CostTrackingBreakdown -----


@dataclass(frozen=True)
class CostTrackingBreakdownResult:
    id: str
    asset_id: str | None
    purchase_order_line_id: str | None
    cost_type: str
    amount: Decimal
    currency: str
    created_at: datetime
    created_by: str | None


@dataclass(frozen=True)
class CostTrackingBreakdownCreate:
    asset_id: str | None = None
    purchase_order_line_id: str | None = None
    cost_type: str = ""
    amount: Decimal = Decimal("0")
    currency: str = ""
    created_by: str | None = None
