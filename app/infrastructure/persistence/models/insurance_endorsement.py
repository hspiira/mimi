"""Insurance endorsement ORM."""

from datetime import date, datetime

from sqlalchemy import Date, DateTime, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func

from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import CuidMixin


class InsuranceEndorsement(CuidMixin, Base):
    """Endorsement/amendment to a policy."""

    __tablename__ = "insurance_endorsement"

    insurance_policy_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("insurance_policy.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    endorsement_number: Mapped[str] = mapped_column(String(64), nullable=False)
    effective_date: Mapped[date] = mapped_column(Date, nullable=False, index=True)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    change_type: Mapped[str | None] = mapped_column(String(32), nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
    created_by: Mapped[str | None] = mapped_column(String(255), nullable=True)

    insurance_policy = relationship(
        "InsurancePolicy",
        back_populates="endorsements",
        foreign_keys=[insurance_policy_id],
    )
