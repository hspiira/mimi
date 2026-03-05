"""add_quotation_table

Revision ID: c3e8f1a2b4d5
Revises: bb16a5d205ac
Create Date: 2026-02-26

"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = "c3e8f1a2b4d5"
down_revision: Union[str, Sequence[str], None] = "bb16a5d205ac"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "quotation",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("purchase_request_id", sa.String(), nullable=False),
        sa.Column("supplier_id", sa.String(), nullable=False),
        sa.Column("amount_minor", sa.Integer(), nullable=False),
        sa.Column("currency", sa.String(), nullable=False),
        sa.Column("status", sa.String(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.ForeignKeyConstraint(["purchase_request_id"], ["purchase_request.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["supplier_id"], ["supplier.id"], ondelete="RESTRICT"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(op.f("ix_quotation_purchase_request_id"), "quotation", ["purchase_request_id"], unique=False)
    op.create_index(op.f("ix_quotation_supplier_id"), "quotation", ["supplier_id"], unique=False)
    op.create_index(op.f("ix_quotation_status"), "quotation", ["status"], unique=False)


def downgrade() -> None:
    op.drop_index(op.f("ix_quotation_status"), table_name="quotation")
    op.drop_index(op.f("ix_quotation_supplier_id"), table_name="quotation")
    op.drop_index(op.f("ix_quotation_purchase_request_id"), table_name="quotation")
    op.drop_table("quotation")
