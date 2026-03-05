"""Procurement invoice ORM (PO-scoped vendor invoice)."""

from datetime import date, datetime

from sqlalchemy import Date, DateTime, ForeignKey, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func

from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import CuidMixin, TimestampMixin


class ProcurementInvoice(CuidMixin, TimestampMixin, Base):
    """Vendor invoice against a purchase order; payment tracking."""

    __tablename__ = "procurement_invoice"

    invoice_number: Mapped[str] = mapped_column(
        String(64), unique=True, nullable=False, index=True
    )
    vendor_invoice_number: Mapped[str | None] = mapped_column(
        String(128), nullable=True
    )
    purchase_order_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("purchase_order.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )
    vendor_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("vendor.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )
    invoice_date: Mapped[date] = mapped_column(Date, nullable=False, index=True)
    due_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    total_amount: Mapped[float] = mapped_column(Numeric(18, 4), nullable=False)
    tax_amount: Mapped[float | None] = mapped_column(Numeric(18, 4), nullable=True)
    currency: Mapped[str] = mapped_column(String(3), nullable=False)
    status: Mapped[str] = mapped_column(String(32), nullable=False, index=True)
    paid_amount: Mapped[float] = mapped_column(
        Numeric(18, 4), nullable=False, server_default="0"
    )
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_by: Mapped[str | None] = mapped_column(String(255), nullable=True)
    updated_by: Mapped[str | None] = mapped_column(String(255), nullable=True)

    lines: Mapped[list["ProcurementInvoiceLine"]] = relationship(
        "ProcurementInvoiceLine",
        back_populates="procurement_invoice",
        cascade="all, delete-orphan",
    )
