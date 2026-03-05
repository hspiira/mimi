"""Insurance policy ORM."""

from datetime import date

from sqlalchemy import Date, ForeignKey, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import CuidMixin, TimestampMixin


class InsurancePolicy(CuidMixin, TimestampMixin, Base):
    """Insurance policy covering assets."""

    __tablename__ = "insurance_policy"

    policy_number: Mapped[str] = mapped_column(
        String(64), unique=True, nullable=False, index=True
    )
    insurer_vendor_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("vendor.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )
    policy_type: Mapped[str] = mapped_column(String(32), nullable=False)
    start_date: Mapped[date] = mapped_column(Date, nullable=False, index=True)
    end_date: Mapped[date] = mapped_column(Date, nullable=False, index=True)
    total_sum_insured_amount: Mapped[float | None] = mapped_column(
        Numeric(18, 4), nullable=True
    )
    total_sum_insured_currency: Mapped[str | None] = mapped_column(
        String(3), nullable=True
    )
    premium_amount: Mapped[float | None] = mapped_column(Numeric(18, 4), nullable=True)
    premium_currency: Mapped[str | None] = mapped_column(String(3), nullable=True)
    deductible_amount: Mapped[float | None] = mapped_column(
        Numeric(18, 4), nullable=True
    )
    status: Mapped[str] = mapped_column(String(32), nullable=False)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_by: Mapped[str | None] = mapped_column(String(255), nullable=True)
    updated_by: Mapped[str | None] = mapped_column(String(255), nullable=True)

    assets: Mapped[list["InsurancePolicyAsset"]] = relationship(
        "InsurancePolicyAsset",
        back_populates="insurance_policy",
        cascade="all, delete-orphan",
    )
    endorsements: Mapped[list["InsuranceEndorsement"]] = relationship(
        "InsuranceEndorsement",
        back_populates="insurance_policy",
        cascade="all, delete-orphan",
    )
