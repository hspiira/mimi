"""Purchase order line ORM model."""

from decimal import Decimal

from sqlalchemy import ForeignKey, Numeric, SmallInteger, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import CuidMixin, TimestampMixin


class PurchaseOrderLine(CuidMixin, TimestampMixin, Base):
    """Line item on a purchase order."""

    __tablename__ = "purchase_order_line"

    purchase_order_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("purchase_order.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    line_number: Mapped[int] = mapped_column(SmallInteger, nullable=False)
    purchase_request_line_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("purchase_request_line.id", ondelete="SET NULL"),
        nullable=True,
    )
    description: Mapped[str] = mapped_column(String(500), nullable=False)
    quantity_ordered: Mapped[Decimal] = mapped_column(Numeric(12, 4), nullable=False)
    quantity_received: Mapped[Decimal] = mapped_column(
        Numeric(12, 4), nullable=False, server_default="0"
    )
    quantity_invoiced: Mapped[Decimal] = mapped_column(
        Numeric(12, 4), nullable=False, server_default="0"
    )
    unit_price: Mapped[Decimal | None] = mapped_column(Numeric(18, 4), nullable=True)
    total_amount: Mapped[Decimal | None] = mapped_column(Numeric(18, 4), nullable=True)
    currency: Mapped[str | None] = mapped_column(String(3), nullable=True)
    asset_category_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("asset_category.id", ondelete="SET NULL"),
        nullable=True,
    )
    asset_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("asset.id", ondelete="SET NULL"),
        nullable=True,
    )

    purchase_order = relationship(
        "PurchaseOrder",
        back_populates="lines",
        foreign_keys=[purchase_order_id],
    )
