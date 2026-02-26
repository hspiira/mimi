"""Budget and budget reservation ORM models."""

from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.domain.enums import BudgetStatus
from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import CuidMixin, TimestampMixin


class Budget(CuidMixin, TimestampMixin, Base):
    """Budget pool. Total reservations cannot exceed amount_minor."""

    __tablename__ = "budget"

    name: Mapped[str] = mapped_column(String, nullable=False, index=True)
    amount_minor: Mapped[int] = mapped_column(Integer, nullable=False)
    currency: Mapped[str] = mapped_column(String, nullable=False)
    status: Mapped[str] = mapped_column(String, nullable=False, index=True)


class BudgetReservation(CuidMixin, TimestampMixin, Base):
    """Reservation of budget against an LPO."""

    __tablename__ = "budget_reservation"

    budget_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("budget.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )
    lpo_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("lpo.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )
    amount_minor: Mapped[int] = mapped_column(Integer, nullable=False)
