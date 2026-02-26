"""Quotation ORM model."""

from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import CuidMixin, TimestampMixin


class Quotation(CuidMixin, TimestampMixin, Base):
    """Quotation table. Links purchase request and supplier with amount and status."""

    __tablename__ = "quotation"

    purchase_request_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("purchase_request.id", ondelete="CASCADE"),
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
