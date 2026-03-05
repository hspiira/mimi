"""Request/response schemas for budget API."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict

from app.domain.enums import BudgetStatus


class BudgetCreate(BaseModel):
    """Request body for creating a budget."""

    name: str
    amount_minor: int
    currency: str


class BudgetResponse(BaseModel):
    """Response body for a budget."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    name: str
    amount_minor: int
    currency: str
    status: BudgetStatus
    created_at: datetime
    updated_at: datetime


class BudgetReservationCreate(BaseModel):
    """Request body for creating a budget reservation."""

    budget_id: str
    lpo_id: str
    amount_minor: int


class BudgetReservationResponse(BaseModel):
    """Response body for a budget reservation."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    budget_id: str
    lpo_id: str
    amount_minor: int
    created_at: datetime
    updated_at: datetime


class BudgetConsumptionCreate(BaseModel):
    consumable_type: str
    consumable_id: str
    amount: float
    currency: str
    description: str | None = None


class BudgetConsumptionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    budget_id: str
    consumable_type: str
    consumable_id: str
    amount: float
    currency: str
    consumed_at: datetime
    description: str | None
    created_at: datetime
    created_by: str | None


class CostTrackingBreakdownCreate(BaseModel):
    asset_id: str | None = None
    purchase_order_line_id: str | None = None
    cost_type: str
    amount: float
    currency: str


class CostTrackingBreakdownResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    asset_id: str | None
    purchase_order_line_id: str | None
    cost_type: str
    amount: float
    currency: str
    created_at: datetime
    created_by: str | None
