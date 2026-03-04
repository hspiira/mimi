"""AssetCategory ORM. Category of asset (hardware, software, etc.)."""

from sqlalchemy import Boolean, ForeignKey, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import CuidMixin, TimestampMixin


class AssetCategory(CuidMixin, TimestampMixin, Base):
    """Asset category. Optional hierarchy; type and depreciation defaults."""

    __tablename__ = "asset_category"

    code: Mapped[str] = mapped_column(String(32), unique=True, nullable=False, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    parent_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("asset_category.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    asset_type: Mapped[str] = mapped_column(String(32), nullable=False, index=True)
    is_taggable: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    requires_serial: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    default_depreciation_method: Mapped[str | None] = mapped_column(String(32), nullable=True)
    default_useful_life_years: Mapped[float | None] = mapped_column(Numeric(5, 2), nullable=True)
