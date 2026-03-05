"""Vendor contract ORM (support, SLA, procurement framework)."""

from datetime import date

from sqlalchemy import Date, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import CuidMixin, TimestampMixin


class VendorContract(CuidMixin, TimestampMixin, Base):
    """Contract with vendor (support, SLA, procurement framework)."""

    __tablename__ = "vendor_contract"

    contract_number: Mapped[str] = mapped_column(
        String(64), unique=True, nullable=False, index=True
    )
    vendor_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("vendor.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )
    contract_type: Mapped[str] = mapped_column(String(32), nullable=False)
    start_date: Mapped[date] = mapped_column(Date, nullable=False, index=True)
    end_date: Mapped[date] = mapped_column(Date, nullable=False, index=True)
    status: Mapped[str] = mapped_column(String(32), nullable=False)
    document_ref: Mapped[str | None] = mapped_column(String(255), nullable=True)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
