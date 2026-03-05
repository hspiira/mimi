"""Insurance policy asset (schedule) ORM."""

from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func

from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import CuidMixin


class InsurancePolicyAsset(CuidMixin, Base):
    """Asset or category covered under a policy; sum insured per item."""

    __tablename__ = "insurance_policy_asset"

    insurance_policy_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("insurance_policy.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    asset_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("asset.id", ondelete="SET NULL"),
        nullable=True,
    )
    asset_category_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("asset_category.id", ondelete="SET NULL"),
        nullable=True,
    )
    sum_insured_amount: Mapped[float | None] = mapped_column(
        Numeric(18, 4), nullable=True
    )
    sum_insured_currency: Mapped[str | None] = mapped_column(
        String(3), nullable=True
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    insurance_policy = relationship(
        "InsurancePolicy",
        back_populates="assets",
        foreign_keys=[insurance_policy_id],
    )
