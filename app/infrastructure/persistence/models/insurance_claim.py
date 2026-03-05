"""Insurance claim ORM."""

from datetime import date, datetime

from sqlalchemy import Date, DateTime, ForeignKey, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import CuidMixin, TimestampMixin


class InsuranceClaim(CuidMixin, TimestampMixin, Base):
    """Claim against insurer (loss, damage, theft)."""

    __tablename__ = "insurance_claim"

    claim_number: Mapped[str] = mapped_column(
        String(64), unique=True, nullable=False, index=True
    )
    insurance_policy_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("insurance_policy.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )
    asset_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("asset.id", ondelete="SET NULL"),
        nullable=True,
    )
    claim_type: Mapped[str] = mapped_column(String(32), nullable=False)
    incident_date: Mapped[date | None] = mapped_column(Date, nullable=True, index=True)
    incident_description: Mapped[str | None] = mapped_column(Text, nullable=True)
    reported_to_insurer_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    status: Mapped[str] = mapped_column(String(32), nullable=False, index=True)
    claimed_amount: Mapped[float | None] = mapped_column(Numeric(18, 4), nullable=True)
    claimed_currency: Mapped[str | None] = mapped_column(String(3), nullable=True)
    approved_amount: Mapped[float | None] = mapped_column(Numeric(18, 4), nullable=True)
    paid_amount: Mapped[float | None] = mapped_column(Numeric(18, 4), nullable=True)
    rejection_reason: Mapped[str | None] = mapped_column(Text, nullable=True)
    closed_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_by: Mapped[str | None] = mapped_column(String(255), nullable=True)
    updated_by: Mapped[str | None] = mapped_column(String(255), nullable=True)

    payouts: Mapped[list["InsuranceClaimPayout"]] = relationship(
        "InsuranceClaimPayout",
        back_populates="insurance_claim",
        cascade="all, delete-orphan",
    )
