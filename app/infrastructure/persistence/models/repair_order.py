"""RepairOrder ORM. Repair workflow (internal or vendor)."""

from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func

from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import CuidMixin, TimestampMixin


class RepairOrder(CuidMixin, TimestampMixin, Base):
    """Repair order. Cost and parts tracking."""

    __tablename__ = "repair_order"

    repair_number: Mapped[str] = mapped_column(String(64), unique=True, nullable=False, index=True)
    asset_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("asset.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )
    fault_report_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("fault_report.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    repair_type: Mapped[str] = mapped_column(String(32), nullable=False)
    status: Mapped[str] = mapped_column(String(32), nullable=False, index=True)
    vendor_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("vendor.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    vendor_reference: Mapped[str | None] = mapped_column(String(128), nullable=True)
    requested_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        index=True,
    )
    approved_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    started_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    estimated_cost_amount: Mapped[float | None] = mapped_column(Numeric(18, 4), nullable=True)
    estimated_cost_currency: Mapped[str | None] = mapped_column(String(3), nullable=True)
    actual_cost_amount: Mapped[float | None] = mapped_column(Numeric(18, 4), nullable=True)
    actual_cost_currency: Mapped[str | None] = mapped_column(String(3), nullable=True)
    branch_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("branch.id", ondelete="SET NULL"),
        nullable=True,
    )
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_by: Mapped[str | None] = mapped_column(String(255), nullable=True)
    updated_by: Mapped[str | None] = mapped_column(String(255), nullable=True)
