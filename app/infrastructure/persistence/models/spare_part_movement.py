"""SparePartMovement ORM. Movement of spare parts (in, out, transfer, adjustment)."""

from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func

from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import CuidMixin


class SparePartMovement(CuidMixin, Base):
    """Spare part movement transaction."""

    __tablename__ = "spare_part_movement"

    spare_part_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("spare_part.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    movement_type: Mapped[str] = mapped_column(String(32), nullable=False)
    quantity: Mapped[float] = mapped_column(Numeric(12, 4), nullable=False)
    from_branch_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("branch.id", ondelete="SET NULL"),
        nullable=True,
    )
    to_branch_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("branch.id", ondelete="SET NULL"),
        nullable=True,
    )
    repair_order_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("repair_order.id", ondelete="SET NULL"),
        nullable=True,
    )
    reference_doc: Mapped[str | None] = mapped_column(String(128), nullable=True)
    movement_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        index=True,
    )
    created_by: Mapped[str | None] = mapped_column(String(255), nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )
