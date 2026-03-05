"""Vendor performance metric ORM (on-time delivery, SLA met, quality)."""

from datetime import date, datetime

from sqlalchemy import Date, DateTime, ForeignKey, Integer, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func

from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import CuidMixin


class VendorPerformanceMetric(CuidMixin, Base):
    """Vendor performance (on-time delivery, SLA met, quality)."""

    __tablename__ = "vendor_performance_metric"

    vendor_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("vendor.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )
    metric_type: Mapped[str] = mapped_column(String(32), nullable=False, index=True)
    period_start: Mapped[date] = mapped_column(Date, nullable=False, index=True)
    period_end: Mapped[date] = mapped_column(Date, nullable=False, index=True)
    value: Mapped[float | None] = mapped_column(Numeric(12, 4), nullable=True)
    count_met: Mapped[int | None] = mapped_column(Integer, nullable=True)
    count_total: Mapped[int | None] = mapped_column(Integer, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
