"""Cost tracking breakdown ORM (e.g. asset cost: purchase + freight + installation)."""

from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func

from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import CuidMixin


class CostTrackingBreakdown(CuidMixin, Base):
    """Cost breakdown line (asset or PO line: purchase, freight, tax, etc.)."""

    __tablename__ = "cost_tracking_breakdown"

    asset_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("asset.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    purchase_order_line_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("purchase_order_line.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    cost_type: Mapped[str] = mapped_column(String(32), nullable=False, index=True)
    amount: Mapped[float] = mapped_column(Numeric(18, 4), nullable=False)
    currency: Mapped[str] = mapped_column(String(3), nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
    created_by: Mapped[str | None] = mapped_column(String(255), nullable=True)
