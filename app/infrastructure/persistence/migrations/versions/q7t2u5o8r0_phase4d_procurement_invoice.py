"""phase4d_procurement_invoice

Revision ID: q7t2u5o8r0
Revises: p6s1t4n7q9
Create Date: 2026

"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = "q7t2u5o8r0"
down_revision: Union[str, Sequence[str], None] = "p6s1t4n7q9"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "procurement_invoice",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("invoice_number", sa.String(64), nullable=False),
        sa.Column("vendor_invoice_number", sa.String(128), nullable=True),
        sa.Column("purchase_order_id", sa.String(), nullable=False),
        sa.Column("vendor_id", sa.String(), nullable=False),
        sa.Column("invoice_date", sa.Date(), nullable=False),
        sa.Column("due_date", sa.Date(), nullable=True),
        sa.Column("total_amount", sa.Numeric(18, 4), nullable=False),
        sa.Column("tax_amount", sa.Numeric(18, 4), nullable=True),
        sa.Column("currency", sa.String(3), nullable=False),
        sa.Column("status", sa.String(32), nullable=False),
        sa.Column("paid_amount", sa.Numeric(18, 4), server_default="0", nullable=False),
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
            ["purchase_order_id"],
            ["purchase_order.id"],
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["vendor_id"],
            ["vendor.id"],
            ondelete="RESTRICT",
        ),
    )
    op.create_index(
        op.f("ix_procurement_invoice_invoice_number"),
        "procurement_invoice",
        ["invoice_number"],
        unique=True,
    )
    op.create_index(
        op.f("ix_procurement_invoice_purchase_order_id"),
        "procurement_invoice",
        ["purchase_order_id"],
        unique=False,
    )
    op.create_index(
        op.f("ix_procurement_invoice_vendor_id"),
        "procurement_invoice",
        ["vendor_id"],
        unique=False,
    )
    op.create_index(
        op.f("ix_procurement_invoice_status"),
        "procurement_invoice",
        ["status"],
        unique=False,
    )
    op.create_index(
        op.f("ix_procurement_invoice_invoice_date"),
        "procurement_invoice",
        ["invoice_date"],
        unique=False,
    )

    op.create_table(
        "procurement_invoice_line",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("invoice_id", sa.String(), nullable=False),
        sa.Column("purchase_order_line_id", sa.String(), nullable=False),
        sa.Column("line_number", sa.SmallInteger(), nullable=False),
        sa.Column("quantity", sa.Numeric(12, 4), nullable=False),
        sa.Column("unit_price", sa.Numeric(18, 4), nullable=True),
        sa.Column("total_amount", sa.Numeric(18, 4), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.ForeignKeyConstraint(
            ["invoice_id"],
            ["procurement_invoice.id"],
            ondelete="CASCADE",
        ),
        sa.ForeignKeyConstraint(
            ["purchase_order_line_id"],
            ["purchase_order_line.id"],
            ondelete="RESTRICT",
        ),
    )
    op.create_index(
        op.f("ix_procurement_invoice_line_invoice_id"),
        "procurement_invoice_line",
        ["invoice_id"],
        unique=False,
    )
    op.create_index(
        op.f("ix_procurement_invoice_line_purchase_order_line_id"),
        "procurement_invoice_line",
        ["purchase_order_line_id"],
        unique=False,
    )


def downgrade() -> None:
    op.drop_index(
        op.f("ix_procurement_invoice_line_purchase_order_line_id"),
        table_name="procurement_invoice_line",
    )
    op.drop_index(
        op.f("ix_procurement_invoice_line_invoice_id"),
        table_name="procurement_invoice_line",
    )
    op.drop_table("procurement_invoice_line")
    op.drop_index(
        op.f("ix_procurement_invoice_invoice_date"),
        table_name="procurement_invoice",
    )
    op.drop_index(
        op.f("ix_procurement_invoice_status"),
        table_name="procurement_invoice",
    )
    op.drop_index(
        op.f("ix_procurement_invoice_vendor_id"),
        table_name="procurement_invoice",
    )
    op.drop_index(
        op.f("ix_procurement_invoice_purchase_order_id"),
        table_name="procurement_invoice",
    )
    op.drop_index(
        op.f("ix_procurement_invoice_invoice_number"),
        table_name="procurement_invoice",
    )
    op.drop_table("procurement_invoice")
