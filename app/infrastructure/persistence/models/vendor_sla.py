"""Vendor SLA definition ORM (response time, resolution time, uptime)."""

from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import CuidMixin, TimestampMixin


class VendorSLA(CuidMixin, TimestampMixin, Base):
    """SLA definition (e.g. response time, resolution time)."""

    __tablename__ = "vendor_sla"

    vendor_contract_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("vendor_contract.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    sla_type: Mapped[str] = mapped_column(String(32), nullable=False)
    target_minutes: Mapped[int | None] = mapped_column(Integer, nullable=True)
    severity_level: Mapped[str | None] = mapped_column(String(32), nullable=True)
