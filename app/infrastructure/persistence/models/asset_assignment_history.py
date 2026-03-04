"""AssetAssignmentHistory ORM. Who had custody/accountability when."""

from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func

from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import CuidMixin


class AssetAssignmentHistory(CuidMixin, Base):
    """Assignment history: custody or accountability over time."""

    __tablename__ = "asset_assignment_history"

    asset_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("asset.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    assignment_type: Mapped[str] = mapped_column(String(32), nullable=False, index=True)
    user_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("users.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    branch_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("branch.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    cost_center_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("cost_center.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    assigned_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )
    unassigned_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    assigned_by: Mapped[str | None] = mapped_column(String(255), nullable=True)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
