"""Budget consumption ORM (consumption of budget for PO, invoice, repair, etc.)."""

from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func

from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import CuidMixin


class BudgetConsumption(CuidMixin, Base):
    """Consumption of budget against a consumable (PO, Invoice, RepairOrder)."""

    __tablename__ = "budget_consumption"

    budget_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("budget.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )
    consumable_type: Mapped[str] = mapped_column(String(64), nullable=False)
    consumable_id: Mapped[str] = mapped_column(String, nullable=False, index=True)
    amount: Mapped[float] = mapped_column(Numeric(18, 4), nullable=False)
    currency: Mapped[str] = mapped_column(String(3), nullable=False)
    consumed_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
        index=True,
    )
    description: Mapped[str | None] = mapped_column(String(255), nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
    created_by: Mapped[str | None] = mapped_column(String(255), nullable=True)
