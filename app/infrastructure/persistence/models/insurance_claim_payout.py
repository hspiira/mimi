"""Insurance claim payout ORM."""

from datetime import date, datetime

from sqlalchemy import Date, DateTime, ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func

from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import CuidMixin


class InsuranceClaimPayout(CuidMixin, Base):
    """Payout against an insurance claim."""

    __tablename__ = "insurance_claim_payout"

    insurance_claim_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("insurance_claim.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    payout_date: Mapped[date] = mapped_column(Date, nullable=False, index=True)
    amount: Mapped[float] = mapped_column(Numeric(18, 4), nullable=False)
    currency: Mapped[str] = mapped_column(String(3), nullable=False)
    reference: Mapped[str | None] = mapped_column(String(128), nullable=True)
    payment_method: Mapped[str | None] = mapped_column(String(32), nullable=True)
    reconciled_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
    created_by: Mapped[str | None] = mapped_column(String(255), nullable=True)

    insurance_claim = relationship(
        "InsuranceClaim",
        back_populates="payouts",
        foreign_keys=[insurance_claim_id],
    )
