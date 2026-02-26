"""Supplier ORM model."""

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import CuidMixin, TimestampMixin


class Supplier(CuidMixin, TimestampMixin, Base):
    """Supplier table. id from CuidMixin, created_at/updated_at from TimestampMixin."""

    __tablename__ = "supplier"

    name: Mapped[str] = mapped_column(String, nullable=False)
