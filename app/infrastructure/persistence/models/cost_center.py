"""CostCenter ORM. Cost center for budgeting and allocation."""

from sqlalchemy import Boolean, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import CuidMixin, TimestampMixin


class CostCenter(CuidMixin, TimestampMixin, Base):
    """Cost center. Optional hierarchy via parent_id."""

    __tablename__ = "cost_center"

    code: Mapped[str] = mapped_column(String(32), unique=True, nullable=False, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    parent_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("cost_center.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    branch_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("branch.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    gl_code: Mapped[str | None] = mapped_column(String(64), nullable=True)
