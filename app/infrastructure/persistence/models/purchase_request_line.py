"""Purchase request line ORM model."""

from decimal import Decimal

from sqlalchemy import ForeignKey, Numeric, SmallInteger, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import CuidMixin, TimestampMixin


class PurchaseRequestLine(CuidMixin, TimestampMixin, Base):
    """Line item on a purchase request."""

    __tablename__ = "purchase_request_line"

    purchase_request_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("purchase_request.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    line_number: Mapped[int] = mapped_column(SmallInteger, nullable=False)
    description: Mapped[str] = mapped_column(String(500), nullable=False)
    quantity: Mapped[Decimal] = mapped_column(Numeric(12, 4), nullable=False)
    unit_of_measure: Mapped[str | None] = mapped_column(String(32), nullable=True)
    estimated_unit_price: Mapped[Decimal | None] = mapped_column(
        Numeric(18, 4), nullable=True
    )
    estimated_total_amount: Mapped[Decimal | None] = mapped_column(
        Numeric(18, 4), nullable=True
    )
    currency: Mapped[str | None] = mapped_column(String(3), nullable=True)
    asset_category_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("asset_category.id", ondelete="SET NULL"),
        nullable=True,
    )
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)

    purchase_request = relationship(
        "PurchaseRequest",
        back_populates="lines",
        foreign_keys=[purchase_request_id],
    )
