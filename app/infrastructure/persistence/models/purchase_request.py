"""Purchase request ORM model."""

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import CuidMixin, TimestampMixin


class PurchaseRequest(CuidMixin, TimestampMixin, Base):
    """Purchase request table. Status-driven lifecycle."""

    __tablename__ = "purchase_request"

    status: Mapped[str] = mapped_column(String, nullable=False, index=True)
    requester_ref: Mapped[str] = mapped_column(String, nullable=False)
    description: Mapped[str] = mapped_column(String, nullable=False, default="")

    lines: Mapped[list["PurchaseRequestLine"]] = relationship(
        "PurchaseRequestLine",
        back_populates="purchase_request",
        cascade="all, delete-orphan",
        order_by="PurchaseRequestLine.line_number",
    )
