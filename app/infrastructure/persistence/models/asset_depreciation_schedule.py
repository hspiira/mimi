"""AssetDepreciationSchedule ORM. Per-asset depreciation period."""

from datetime import date, datetime

from sqlalchemy import Boolean, Date, DateTime, ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func

from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import CuidMixin


class AssetDepreciationSchedule(CuidMixin, Base):
    """Depreciation schedule row per asset per period."""

    __tablename__ = "asset_depreciation_schedule"

    asset_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("asset.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    period_start: Mapped[date] = mapped_column(Date, nullable=False, index=True)
    period_end: Mapped[date] = mapped_column(Date, nullable=False, index=True)
    opening_book_value: Mapped[float] = mapped_column(Numeric(18, 4), nullable=False)
    depreciation_amount: Mapped[float] = mapped_column(Numeric(18, 4), nullable=False)
    closing_book_value: Mapped[float] = mapped_column(Numeric(18, 4), nullable=False)
    currency: Mapped[str] = mapped_column(String(3), nullable=False)
    method: Mapped[str] = mapped_column(String(32), nullable=False)
    useful_life_years: Mapped[float | None] = mapped_column(Numeric(5, 2), nullable=True)
    posted_to_gl: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    gl_journal_ref: Mapped[str | None] = mapped_column(String(128), nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )
    created_by: Mapped[str | None] = mapped_column(String(255), nullable=True)
