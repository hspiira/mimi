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
