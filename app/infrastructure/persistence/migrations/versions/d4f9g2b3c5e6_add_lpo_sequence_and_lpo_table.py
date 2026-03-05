"""add_lpo_sequence_and_lpo_table

Revision ID: d4f9g2b3c5e6
Revises: c3e8f1a2b4d5
Create Date: 2026-02-26

"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = "d4f9g2b3c5e6"
down_revision: Union[str, Sequence[str], None] = "c3e8f1a2b4d5"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "lpo_sequence",
        sa.Column("year", sa.Integer(), nullable=False),
        sa.Column("next_value", sa.Integer(), nullable=False),
        sa.PrimaryKeyConstraint("year"),
    )
    op.create_table(
        "lpo",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("lpo_number", sa.String(), nullable=False),
        sa.Column("quotation_id", sa.String(), nullable=False),
        sa.Column("purchase_request_id", sa.String(), nullable=False),
        sa.Column("supplier_id", sa.String(), nullable=False),
        sa.Column("amount_minor", sa.Integer(), nullable=False),
        sa.Column("currency", sa.String(), nullable=False),
        sa.Column("status", sa.String(), nullable=False),
        sa.Column("issued_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.ForeignKeyConstraint(["quotation_id"], ["quotation.id"], ondelete="RESTRICT"),
        sa.ForeignKeyConstraint(["purchase_request_id"], ["purchase_request.id"], ondelete="RESTRICT"),
        sa.ForeignKeyConstraint(["supplier_id"], ["supplier.id"], ondelete="RESTRICT"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(op.f("ix_lpo_lpo_number"), "lpo", ["lpo_number"], unique=True)
    op.create_index(op.f("ix_lpo_quotation_id"), "lpo", ["quotation_id"], unique=False)
    op.create_index(op.f("ix_lpo_purchase_request_id"), "lpo", ["purchase_request_id"], unique=False)
    op.create_index(op.f("ix_lpo_supplier_id"), "lpo", ["supplier_id"], unique=False)
    op.create_index(op.f("ix_lpo_status"), "lpo", ["status"], unique=False)


def downgrade() -> None:
    op.drop_index(op.f("ix_lpo_status"), table_name="lpo")
    op.drop_index(op.f("ix_lpo_supplier_id"), table_name="lpo")
    op.drop_index(op.f("ix_lpo_purchase_request_id"), table_name="lpo")
    op.drop_index(op.f("ix_lpo_quotation_id"), table_name="lpo")
    op.drop_index(op.f("ix_lpo_lpo_number"), table_name="lpo")
    op.drop_table("lpo")
    op.drop_table("lpo_sequence")
