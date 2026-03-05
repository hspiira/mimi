"""phase6_budget_consumption_cost_tracking

Revision ID: t0w5x8r1u3
Revises: s9v4w7q0t2
Create Date: 2026

"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = "t0w5x8r1u3"
down_revision: Union[str, Sequence[str], None] = "s9v4w7q0t2"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "budget_consumption",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("budget_id", sa.String(), nullable=False),
        sa.Column("consumable_type", sa.String(64), nullable=False),
        sa.Column("consumable_id", sa.String(), nullable=False),
        sa.Column("amount", sa.Numeric(18, 4), nullable=False),
        sa.Column("currency", sa.String(3), nullable=False),
        sa.Column(
            "consumed_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column("description", sa.String(255), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column("created_by", sa.String(255), nullable=True),
        sa.PrimaryKeyConstraint("id"),
        sa.ForeignKeyConstraint(
            ["budget_id"],
            ["budget.id"],
            ondelete="RESTRICT",
        ),
    )
    op.create_index(
        "ix_budget_consumption_budget_id",
        "budget_consumption",
        ["budget_id"],
        unique=False,
    )
    op.create_index(
        "ix_budget_consumption_consumable_id",
        "budget_consumption",
        ["consumable_id"],
        unique=False,
    )
    op.create_index(
        "ix_budget_consumption_consumed_at",
        "budget_consumption",
        ["consumed_at"],
        unique=False,
    )

    op.create_table(
        "cost_tracking_breakdown",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("asset_id", sa.String(), nullable=True),
        sa.Column("purchase_order_line_id", sa.String(), nullable=True),
        sa.Column("cost_type", sa.String(32), nullable=False),
        sa.Column("amount", sa.Numeric(18, 4), nullable=False),
        sa.Column("currency", sa.String(3), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column("created_by", sa.String(255), nullable=True),
        sa.PrimaryKeyConstraint("id"),
        sa.ForeignKeyConstraint(
            ["asset_id"],
            ["asset.id"],
            ondelete="SET NULL",
        ),
        sa.ForeignKeyConstraint(
            ["purchase_order_line_id"],
            ["purchase_order_line.id"],
            ondelete="SET NULL",
        ),
    )
    op.create_index(
        "ix_cost_tracking_breakdown_asset_id",
        "cost_tracking_breakdown",
        ["asset_id"],
        unique=False,
    )
    op.create_index(
        "ix_cost_tracking_breakdown_purchase_order_line_id",
        "cost_tracking_breakdown",
        ["purchase_order_line_id"],
        unique=False,
    )
    op.create_index(
        "ix_cost_tracking_breakdown_cost_type",
        "cost_tracking_breakdown",
        ["cost_type"],
        unique=False,
    )


def downgrade() -> None:
    op.drop_index(
        "ix_cost_tracking_breakdown_cost_type",
        table_name="cost_tracking_breakdown",
    )
    op.drop_index(
        "ix_cost_tracking_breakdown_purchase_order_line_id",
        table_name="cost_tracking_breakdown",
    )
    op.drop_index(
        "ix_cost_tracking_breakdown_asset_id",
        table_name="cost_tracking_breakdown",
    )
    op.drop_table("cost_tracking_breakdown")

    op.drop_index(
        "ix_budget_consumption_consumed_at",
        table_name="budget_consumption",
    )
    op.drop_index(
        "ix_budget_consumption_consumable_id",
        table_name="budget_consumption",
    )
    op.drop_index(
        "ix_budget_consumption_budget_id",
        table_name="budget_consumption",
    )
    op.drop_table("budget_consumption")
