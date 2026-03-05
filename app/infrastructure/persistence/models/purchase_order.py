"""Purchase order ORM model."""

from datetime import date, datetime

from sqlalchemy import Date, DateTime, ForeignKey, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import CuidMixin, TimestampMixin


class PurchaseOrder(CuidMixin, TimestampMixin, Base):
    """Purchase order (after approval); links to vendor, receipt, invoice."""

    __tablename__ = "purchase_order"

    po_number: Mapped[str] = mapped_column(String(64), unique=True, nullable=False, index=True)
    purchase_request_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("purchase_request.id", ondelete="SET NULL"),
        nullable=True,
    )
    vendor_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("vendor.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )
    status: Mapped[str] = mapped_column(String(32), nullable=False, index=True)
    order_date: Mapped[date] = mapped_column(Date, nullable=False, index=True)
    requested_delivery_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    branch_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("branch.id", ondelete="SET NULL"),
        nullable=True,
    )
    cost_center_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("cost_center.id", ondelete="SET NULL"),
        nullable=True,
    )
    total_amount: Mapped[float | None] = mapped_column(Numeric(18, 4), nullable=True)
    currency: Mapped[str] = mapped_column(String(3), nullable=False)
    sent_to_vendor_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    acknowledged_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    closed_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_by: Mapped[str | None] = mapped_column(String(255), nullable=True)
    updated_by: Mapped[str | None] = mapped_column(String(255), nullable=True)

    lines: Mapped[list["PurchaseOrderLine"]] = relationship(
        "PurchaseOrderLine",
        back_populates="purchase_order",
        cascade="all, delete-orphan",
        order_by="PurchaseOrderLine.line_number",
    )
