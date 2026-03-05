"""phase4e_procurement_payment

Revision ID: r8u3v6p9s1
Revises: q7t2u5o8r0
Create Date: 2026

"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = "r8u3v6p9s1"
down_revision: Union[str, Sequence[str], None] = "q7t2u5o8r0"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Procurement payments (against procurement_invoice)
    op.create_table(
        "procurement_payment",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("payment_reference", sa.String(128), nullable=False),
        sa.Column("procurement_invoice_id", sa.String(), nullable=False),
        sa.Column("amount", sa.Numeric(18, 4), nullable=False),
        sa.Column("currency", sa.String(3), nullable=False),
        sa.Column("payment_date", sa.Date(), nullable=False),
        sa.Column("payment_method", sa.String(32), nullable=True),
        sa.Column("bank_reference", sa.String(128), nullable=True),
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
            ["procurement_invoice_id"],
            ["procurement_invoice.id"],
            ondelete="RESTRICT",
        ),
    )
    op.create_index(
        op.f("ix_procurement_payment_payment_reference"),
        "procurement_payment",
        ["payment_reference"],
        unique=True,
    )
    op.create_index(
        op.f("ix_procurement_payment_procurement_invoice_id"),
        "procurement_payment",
        ["procurement_invoice_id"],
        unique=False,
    )
    op.create_index(
        op.f("ix_procurement_payment_payment_date"),
        "procurement_payment",
        ["payment_date"],
        unique=False,
    )

    # Align existing payment table with doc (optional columns for LPO payments)
    op.add_column("payment", sa.Column("payment_reference", sa.String(128), nullable=True))
    op.add_column("payment", sa.Column("payment_date", sa.Date(), nullable=True))
    op.add_column("payment", sa.Column("payment_method", sa.String(32), nullable=True))
    op.add_column("payment", sa.Column("bank_reference", sa.String(128), nullable=True))
    op.add_column("payment", sa.Column("created_by", sa.String(255), nullable=True))


def downgrade() -> None:
    op.drop_column("payment", "created_by")
    op.drop_column("payment", "bank_reference")
    op.drop_column("payment", "payment_method")
    op.drop_column("payment", "payment_date")
    op.drop_column("payment", "payment_reference")

    op.drop_index(
        op.f("ix_procurement_payment_payment_date"),
        table_name="procurement_payment",
    )
    op.drop_index(
        op.f("ix_procurement_payment_procurement_invoice_id"),
        table_name="procurement_payment",
    )
    op.drop_index(
        op.f("ix_procurement_payment_payment_reference"),
        table_name="procurement_payment",
    )
    op.drop_table("procurement_payment")
