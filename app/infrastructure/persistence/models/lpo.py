"""LPO ORM model."""

from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func

from app.domain.enums import LpoStatus
from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import CuidMixin, TimestampMixin


class LpoSequence(Base):
    """Sequence per year for LPO numbers. Single row per year."""

    __tablename__ = "lpo_sequence"

    year: Mapped[int] = mapped_column(Integer, primary_key=True)
    next_value: Mapped[int] = mapped_column(Integer, nullable=False, default=1)


class Lpo(CuidMixin, TimestampMixin, Base):
    """LPO table. Central commitment; lpo_number is unique and immutable."""

    __tablename__ = "lpo"

    lpo_number: Mapped[str] = mapped_column(String, unique=True, nullable=False, index=True)
    quotation_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("quotation.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )
    purchase_request_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("purchase_request.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )
    supplier_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("supplier.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )
    amount_minor: Mapped[int] = mapped_column(Integer, nullable=False)
    currency: Mapped[str] = mapped_column(String, nullable=False)
    status: Mapped[str] = mapped_column(String, nullable=False, index=True)
    issued_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=True,
    )
