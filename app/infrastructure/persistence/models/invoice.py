"""Invoice ORM model."""

from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.domain.enums import InvoiceStatus
from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import CuidMixin, TimestampMixin


class Invoice(CuidMixin, TimestampMixin, Base):
    """Invoice table. Invoiced amount per LPO cannot exceed delivered value."""

    __tablename__ = "invoice"

    lpo_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("lpo.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )
    amount_minor: Mapped[int] = mapped_column(Integer, nullable=False)
    currency: Mapped[str] = mapped_column(String, nullable=False)
    status: Mapped[str] = mapped_column(String, nullable=False, index=True)
