"""phase4c_goods_receipt

Revision ID: p6s1t4n7q9
Revises: o5r0s3m6p8
Create Date: 2026

"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = "p6s1t4n7q9"
down_revision: Union[str, Sequence[str], None] = "o5r0s3m6p8"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "goods_receipt",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("receipt_number", sa.String(64), nullable=False),
        sa.Column("purchase_order_id", sa.String(), nullable=False),
        sa.Column(
            "received_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column("received_by_user_id", sa.String(), nullable=True),
        sa.Column("branch_id", sa.String(), nullable=True),
        sa.Column("notes", sa.Text(), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column("created_by", sa.String(255), nullable=True),
        sa.PrimaryKeyConstraint("id"),
        sa.ForeignKeyConstraint(
            ["purchase_order_id"],
            ["purchase_order.id"],
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["received_by_user_id"],
            ["users.id"],
            ondelete="SET NULL",
        ),
        sa.ForeignKeyConstraint(
            ["branch_id"],
            ["branch.id"],
            ondelete="SET NULL",
        ),
    )
    op.create_index(
        op.f("ix_goods_receipt_receipt_number"),
        "goods_receipt",
        ["receipt_number"],
        unique=True,
    )
    op.create_index(
        op.f("ix_goods_receipt_purchase_order_id"),
        "goods_receipt",
        ["purchase_order_id"],
        unique=False,
    )
    op.create_index(
        op.f("ix_goods_receipt_received_at"),
        "goods_receipt",
        ["received_at"],
        unique=False,
    )

    op.create_table(
        "goods_receipt_line",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("goods_receipt_id", sa.String(), nullable=False),
        sa.Column("purchase_order_line_id", sa.String(), nullable=False),
        sa.Column("quantity_received", sa.Numeric(12, 4), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.ForeignKeyConstraint(
            ["goods_receipt_id"],
            ["goods_receipt.id"],
            ondelete="CASCADE",
        ),
        sa.ForeignKeyConstraint(
            ["purchase_order_line_id"],
            ["purchase_order_line.id"],
            ondelete="RESTRICT",
        ),
    )
    op.create_index(
        op.f("ix_goods_receipt_line_goods_receipt_id"),
        "goods_receipt_line",
        ["goods_receipt_id"],
        unique=False,
    )
    op.create_index(
        op.f("ix_goods_receipt_line_purchase_order_line_id"),
        "goods_receipt_line",
        ["purchase_order_line_id"],
        unique=False,
    )


def downgrade() -> None:
    op.drop_index(
        op.f("ix_goods_receipt_line_purchase_order_line_id"),
        table_name="goods_receipt_line",
    )
    op.drop_index(
        op.f("ix_goods_receipt_line_goods_receipt_id"),
        table_name="goods_receipt_line",
    )
    op.drop_table("goods_receipt_line")
    op.drop_index(op.f("ix_goods_receipt_received_at"), table_name="goods_receipt")
    op.drop_index(
        op.f("ix_goods_receipt_purchase_order_id"),
        table_name="goods_receipt",
    )
    op.drop_index(op.f("ix_goods_receipt_receipt_number"), table_name="goods_receipt")
    op.drop_table("goods_receipt")
