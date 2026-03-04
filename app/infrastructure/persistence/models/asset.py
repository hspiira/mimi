"""Asset ORM. Core IT asset (aggregate root)."""

from datetime import datetime

from sqlalchemy import Boolean, DateTime, ForeignKey, Numeric, String, Text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.infrastructure.persistence.database import Base
from app.infrastructure.persistence.models.mixins import CuidMixin, TimestampMixin


class Asset(CuidMixin, TimestampMixin, Base):
    """IT Asset. Aggregate root for lifecycle, tagging, allocation, valuation."""

    __tablename__ = "asset"

    asset_number: Mapped[str] = mapped_column(String(64), unique=True, nullable=False, index=True)
    secondary_tag: Mapped[str | None] = mapped_column(String(64), nullable=True)
    serial_number: Mapped[str | None] = mapped_column(String(128), nullable=True)
    category_id: Mapped[str] = mapped_column(
        String,
        ForeignKey("asset_category.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    model: Mapped[str | None] = mapped_column(String(255), nullable=True)
    manufacturer: Mapped[str | None] = mapped_column(String(255), nullable=True)
    status: Mapped[str] = mapped_column(String(32), nullable=False, index=True)
    condition: Mapped[str | None] = mapped_column(String(32), nullable=True, index=True)
    tag_scheme_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("tag_scheme.id", ondelete="SET NULL"),
        nullable=True,
    )
    lpo_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("lpo.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    supplier_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("supplier.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    purchase_price_amount: Mapped[float | None] = mapped_column(Numeric(18, 4), nullable=True)
    purchase_price_currency: Mapped[str | None] = mapped_column(String(3), nullable=True)
    purchase_date: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    received_date: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    commissioned_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    retired_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    disposed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    disposal_method: Mapped[str | None] = mapped_column(String(32), nullable=True)
    disposal_reference: Mapped[str | None] = mapped_column(String(128), nullable=True)
    current_book_value_amount: Mapped[float | None] = mapped_column(Numeric(18, 4), nullable=True)
    current_book_value_currency: Mapped[str | None] = mapped_column(String(3), nullable=True)
    last_valuation_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    branch_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("branch.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    cost_center_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("cost_center.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    custodian_user_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("users.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    accountable_user_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("users.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    owning_branch_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("branch.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    parent_asset_id: Mapped[str | None] = mapped_column(
        String,
        ForeignKey("asset.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    is_component: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    custom_attributes: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    soft_deleted_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
        index=True,
    )
    created_by: Mapped[str | None] = mapped_column(String(255), nullable=True)
    updated_by: Mapped[str | None] = mapped_column(String(255), nullable=True)
