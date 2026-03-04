"""Warranty ORM. Warranty period and terms per asset."""

from datetime import date

from sqlalchemy import Date, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import CuidMixin, TimestampMixin


class Warranty(CuidMixin, TimestampMixin, Base):
    """Warranty per asset (or batch)."""

    __tablename__ = "warranty"

    asset_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("asset.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    vendor_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("vendor.id", ondelete="SET NULL"),
        nullable=True,
    )
    warranty_type: Mapped[str | None] = mapped_column(String(32), nullable=True)
    start_date: Mapped[date] = mapped_column(Date, nullable=False, index=True)
    end_date: Mapped[date] = mapped_column(Date, nullable=False, index=True)
    status: Mapped[str] = mapped_column(String(32), nullable=False)
    reference_number: Mapped[str | None] = mapped_column(String(128), nullable=True)
    terms: Mapped[str | None] = mapped_column(Text, nullable=True)
