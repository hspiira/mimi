"""Procurement invoice line ORM."""

from decimal import Decimal
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Numeric, SmallInteger, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func

from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import CuidMixin


class ProcurementInvoiceLine(CuidMixin, Base):
    """Invoice line linked to a purchase order line."""

    __tablename__ = "procurement_invoice_line"

    invoice_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("procurement_invoice.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    purchase_order_line_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("purchase_order_line.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )
    line_number: Mapped[int] = mapped_column(SmallInteger, nullable=False)
    quantity: Mapped[Decimal] = mapped_column(Numeric(12, 4), nullable=False)
    unit_price: Mapped[Decimal | None] = mapped_column(Numeric(18, 4), nullable=True)
    total_amount: Mapped[Decimal | None] = mapped_column(Numeric(18, 4), nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    procurement_invoice = relationship(
        "ProcurementInvoice",
        back_populates="lines",
        foreign_keys=[invoice_id],
    )
