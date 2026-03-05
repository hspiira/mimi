"""phase4b_purchase_order

Revision ID: o5r0s3m6p8
Revises: n4q9r2l5o7
Create Date: 2026

"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = "o5r0s3m6p8"
down_revision: Union[str, Sequence[str], None] = "n4q9r2l5o7"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "purchase_order",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("po_number", sa.String(64), nullable=False),
        sa.Column("purchase_request_id", sa.String(), nullable=True),
        sa.Column("vendor_id", sa.String(), nullable=False),
        sa.Column("status", sa.String(32), nullable=False),
        sa.Column("order_date", sa.Date(), nullable=False),
        sa.Column("requested_delivery_date", sa.Date(), nullable=True),
        sa.Column("branch_id", sa.String(), nullable=True),
        sa.Column("cost_center_id", sa.String(), nullable=True),
        sa.Column("total_amount", sa.Numeric(18, 4), nullable=True),
        sa.Column("currency", sa.String(3), nullable=False),
        sa.Column("sent_to_vendor_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("acknowledged_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("closed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("notes", sa.Text(), nullable=True),
        sa.Column("created_by", sa.String(255), nullable=True),
        sa.Column("updated_by", sa.String(255), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.ForeignKeyConstraint(
            ["purchase_request_id"],
            ["purchase_request.id"],
            ondelete="SET NULL",
        ),
        sa.ForeignKeyConstraint(
            ["vendor_id"],
            ["vendor.id"],
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["branch_id"],
            ["branch.id"],
            ondelete="SET NULL",
        ),
        sa.ForeignKeyConstraint(
            ["cost_center_id"],
            ["cost_center.id"],
            ondelete="SET NULL",
        ),
    )
    op.create_index(
        op.f("ix_purchase_order_po_number"),
        "purchase_order",
        ["po_number"],
        unique=True,
    )
    op.create_index(
        op.f("ix_purchase_order_status"),
        "purchase_order",
        ["status"],
        unique=False,
    )
    op.create_index(
        op.f("ix_purchase_order_vendor_id"),
        "purchase_order",
        ["vendor_id"],
        unique=False,
    )
    op.create_index(
        op.f("ix_purchase_order_order_date"),
        "purchase_order",
        ["order_date"],
        unique=False,
    )

    op.create_table(
        "purchase_order_line",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("purchase_order_id", sa.String(), nullable=False),
        sa.Column("line_number", sa.SmallInteger(), nullable=False),
        sa.Column("purchase_request_line_id", sa.String(), nullable=True),
        sa.Column("description", sa.String(500), nullable=False),
        sa.Column("quantity_ordered", sa.Numeric(12, 4), nullable=False),
        sa.Column("quantity_received", sa.Numeric(12, 4), server_default="0", nullable=False),
        sa.Column("quantity_invoiced", sa.Numeric(12, 4), server_default="0", nullable=False),
        sa.Column("unit_price", sa.Numeric(18, 4), nullable=True),
        sa.Column("total_amount", sa.Numeric(18, 4), nullable=True),
        sa.Column("currency", sa.String(3), nullable=True),
        sa.Column("asset_category_id", sa.String(), nullable=True),
        sa.Column("asset_id", sa.String(), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.ForeignKeyConstraint(
            ["purchase_order_id"],
            ["purchase_order.id"],
            ondelete="CASCADE",
        ),
        sa.ForeignKeyConstraint(
            ["purchase_request_line_id"],
            ["purchase_request_line.id"],
            ondelete="SET NULL",
        ),
        sa.ForeignKeyConstraint(
            ["asset_category_id"],
            ["asset_category.id"],
            ondelete="SET NULL",
        ),
        sa.ForeignKeyConstraint(
            ["asset_id"],
            ["asset.id"],
            ondelete="SET NULL",
        ),
    )
    op.create_index(
        op.f("ix_purchase_order_line_purchase_order_id"),
        "purchase_order_line",
        ["purchase_order_id"],
        unique=False,
    )


def downgrade() -> None:
    op.drop_index(
        op.f("ix_purchase_order_line_purchase_order_id"),
        table_name="purchase_order_line",
    )
    op.drop_table("purchase_order_line")
    op.drop_index(op.f("ix_purchase_order_order_date"), table_name="purchase_order")
    op.drop_index(op.f("ix_purchase_order_vendor_id"), table_name="purchase_order")
    op.drop_index(op.f("ix_purchase_order_status"), table_name="purchase_order")
    op.drop_index(op.f("ix_purchase_order_po_number"), table_name="purchase_order")
    op.drop_table("purchase_order")
