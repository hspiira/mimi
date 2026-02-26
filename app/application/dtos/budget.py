"""DTOs for budget use cases."""

from dataclasses import dataclass
from datetime import datetime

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
