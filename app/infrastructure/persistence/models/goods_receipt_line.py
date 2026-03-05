"""Goods receipt line ORM model."""

from datetime import datetime
from decimal import Decimal

from sqlalchemy import DateTime, ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func

from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import CuidMixin


class GoodsReceiptLine(CuidMixin, Base):
    """Per-line receipt quantity."""

    __tablename__ = "goods_receipt_line"

    goods_receipt_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("goods_receipt.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    purchase_order_line_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("purchase_order_line.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )
    quantity_received: Mapped[Decimal] = mapped_column(Numeric(12, 4), nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    goods_receipt = relationship(
        "GoodsReceipt",
        back_populates="lines",
        foreign_keys=[goods_receipt_id],
    )
