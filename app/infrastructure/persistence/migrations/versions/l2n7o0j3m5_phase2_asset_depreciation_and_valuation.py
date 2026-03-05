"""phase2_asset_depreciation_and_valuation

Revision ID: l2n7o0j3m5
Revises: k1m6n9i2l4
Create Date: 2026

"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = "l2n7o0j3m5"
down_revision: Union[str, Sequence[str], None] = "k1m6n9i2l4"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "asset_depreciation_schedule",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("asset_id", sa.String(), nullable=False),
        sa.Column("period_start", sa.Date(), nullable=False),
        sa.Column("period_end", sa.Date(), nullable=False),
        sa.Column("opening_book_value", sa.Numeric(18, 4), nullable=False),
        sa.Column("depreciation_amount", sa.Numeric(18, 4), nullable=False),
        sa.Column("closing_book_value", sa.Numeric(18, 4), nullable=False),
        sa.Column("currency", sa.String(3), nullable=False),
        sa.Column("method", sa.String(32), nullable=False),
        sa.Column("useful_life_years", sa.Numeric(5, 2), nullable=True),
        sa.Column("posted_to_gl", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column("gl_journal_ref", sa.String(128), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("created_by", sa.String(255), nullable=True),
        sa.PrimaryKeyConstraint("id"),
        sa.ForeignKeyConstraint(["asset_id"], ["asset.id"], ondelete="CASCADE"),
    )
    op.create_index(
        op.f("ix_asset_depreciation_schedule_asset_id"),
        "asset_depreciation_schedule",
        ["asset_id"],
        unique=False,
    )
    op.create_index(
        op.f("ix_asset_depreciation_schedule_period_start"),
        "asset_depreciation_schedule",
        ["period_start"],
        unique=False,
    )
    op.create_index(
        op.f("ix_asset_depreciation_schedule_period_end"),
        "asset_depreciation_schedule",
        ["period_end"],
        unique=False,
    )

    op.create_table(
        "asset_valuation_history",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("asset_id", sa.String(), nullable=False),
        sa.Column("as_at_date", sa.Date(), nullable=False),
        sa.Column("book_value_amount", sa.Numeric(18, 4), nullable=False),
        sa.Column("currency", sa.String(3), nullable=False),
        sa.Column("valuation_type", sa.String(32), nullable=False),
        sa.Column("reason", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("created_by", sa.String(255), nullable=True),
        sa.PrimaryKeyConstraint("id"),
        sa.ForeignKeyConstraint(["asset_id"], ["asset.id"], ondelete="CASCADE"),
    )
    op.create_index(
        op.f("ix_asset_valuation_history_asset_id"),
        "asset_valuation_history",
        ["asset_id"],
        unique=False,
    )
    op.create_index(
        op.f("ix_asset_valuation_history_as_at_date"),
        "asset_valuation_history",
        ["as_at_date"],
        unique=False,
    )


def downgrade() -> None:
    op.drop_index(
        op.f("ix_asset_valuation_history_as_at_date"),
        table_name="asset_valuation_history",
    )
    op.drop_index(
        op.f("ix_asset_valuation_history_asset_id"),
        table_name="asset_valuation_history",
    )
    op.drop_table("asset_valuation_history")
    op.drop_index(
        op.f("ix_asset_depreciation_schedule_period_end"),
        table_name="asset_depreciation_schedule",
    )
    op.drop_index(
        op.f("ix_asset_depreciation_schedule_period_start"),
        table_name="asset_depreciation_schedule",
    )
    op.drop_index(
        op.f("ix_asset_depreciation_schedule_asset_id"),
        table_name="asset_depreciation_schedule",
    )
    op.drop_table("asset_depreciation_schedule")
