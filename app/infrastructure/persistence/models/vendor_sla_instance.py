"""Vendor SLA instance ORM (per fault/repair; status and breach)."""

from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func

from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import CuidMixin


class VendorSLAInstance(CuidMixin, Base):
    """One SLA instance (e.g. per fault/repair); status and breach."""

    __tablename__ = "vendor_sla_instance"

    vendor_sla_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("vendor_sla.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    repair_order_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("repair_order.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    started_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
        index=True,
    )
    due_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True, index=True
    )
    completed_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    status: Mapped[str] = mapped_column(String(32), nullable=False, index=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
