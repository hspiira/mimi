"""RepairSparePartUsage ORM. Spare parts consumed in a repair."""

from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func

from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import CuidMixin


class RepairSparePartUsage(CuidMixin, Base):
    """Spare part usage on a repair order."""

    __tablename__ = "repair_spare_part_usage"

    repair_order_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("repair_order.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    spare_part_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("spare_part.id", ondelete="RESTRICT"),
        nullable=False,
    )
    quantity: Mapped[float] = mapped_column(Numeric(12, 4), nullable=False)
    unit_cost_amount: Mapped[float | None] = mapped_column(Numeric(18, 4), nullable=True)
    unit_cost_currency: Mapped[str | None] = mapped_column(String(3), nullable=True)
    total_cost_amount: Mapped[float | None] = mapped_column(Numeric(18, 4), nullable=True)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )
