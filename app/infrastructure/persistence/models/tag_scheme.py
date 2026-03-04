"""TagScheme ORM. Barcode/RFID tag encoding scheme."""

from sqlalchemy import Boolean, SmallInteger, String
from sqlalchemy.orm import Mapped, mapped_column

from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import CuidMixin, TimestampMixin


class TagScheme(CuidMixin, TimestampMixin, Base):
    """Tag scheme for asset numbering."""

    __tablename__ = "tag_scheme"

    code: Mapped[str] = mapped_column(String(32), unique=True, nullable=False, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    format_pattern: Mapped[str | None] = mapped_column(String(128), nullable=True)
    prefix: Mapped[str | None] = mapped_column(String(16), nullable=True)
    length_min: Mapped[int | None] = mapped_column(SmallInteger, nullable=True)
    length_max: Mapped[int | None] = mapped_column(SmallInteger, nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
