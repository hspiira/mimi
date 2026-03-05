"""Claim ORM model. Links to LPO (e.g. insurance claim reference)."""

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from app.domain.enums import ClaimStatus
from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import CuidMixin, TimestampMixin


class Claim(CuidMixin, TimestampMixin, Base):
    """Claim table. References LPO."""

    __tablename__ = "claim"

    lpo_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("lpo.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )
    reference_number: Mapped[str] = mapped_column(String, nullable=False, index=True)
    description: Mapped[str] = mapped_column(String, nullable=False, default="")
    status: Mapped[str] = mapped_column(String, nullable=False, index=True)
