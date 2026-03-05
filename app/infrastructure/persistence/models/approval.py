"""Approval ORM model (polymorphic: PurchaseRequest, PurchaseOrder, etc.)."""

from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, SmallInteger, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import CuidMixin, TimestampMixin


class Approval(CuidMixin, TimestampMixin, Base):
    """Single approval step in a multi-level approval chain."""

    __tablename__ = "approval"

    approvable_type: Mapped[str] = mapped_column(String(64), nullable=False)
    approvable_id: Mapped[str] = mapped_column(String, nullable=False, index=True)
    approval_level: Mapped[int] = mapped_column(SmallInteger, nullable=False)
    status: Mapped[str] = mapped_column(String(32), nullable=False, index=True)
    approver_user_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("users.id", ondelete="SET NULL"),
        nullable=True,
    )
    due_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    decided_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    decision_notes: Mapped[str | None] = mapped_column(Text, nullable=True)
