"""SparePart ORM. Spare parts stock for repairs."""

from decimal import Decimal

from sqlalchemy import Boolean, ForeignKey, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import CuidMixin, TimestampMixin


class SparePart(CuidMixin, TimestampMixin, Base):
    """Spare part. Inventory for repairs."""

    __tablename__ = "spare_part"

    code: Mapped[str] = mapped_column(String(64), unique=True, nullable=False, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    part_number: Mapped[str | None] = mapped_column(String(128), nullable=True)
    category_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("asset_category.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    unit_of_measure: Mapped[str] = mapped_column(String(32), nullable=False)
    reorder_level: Mapped[Decimal | None] = mapped_column(Numeric(12, 4), nullable=True)
    quantity_on_hand: Mapped[Decimal] = mapped_column(Numeric(12, 4), nullable=False, default=0)
    branch_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("branch.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    standard_cost_amount: Mapped[Decimal | None] = mapped_column(Numeric(18, 4), nullable=True)
    standard_cost_currency: Mapped[str | None] = mapped_column(String(3), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
