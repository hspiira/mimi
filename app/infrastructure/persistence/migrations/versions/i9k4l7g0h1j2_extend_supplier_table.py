"""extend_supplier_table

Revision ID: i9k4l7g0h1j2
Revises: h8j3k6f9g0i1
Create Date: 2026-03-04

"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = "i9k4l7g0h1j2"
down_revision: Union[str, Sequence[str], None] = "h8j3k6f9g0i1"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        "supplier",
        sa.Column(
            "status",
            sa.String(32),
            nullable=False,
            server_default=sa.text("'active'"),
        ),
    )
    op.add_column(
        "supplier",
        sa.Column("code", sa.String(64), nullable=True),
    )
    op.add_column(
        "supplier",
        sa.Column("contact_email", sa.String(255), nullable=True),
    )
    op.add_column(
        "supplier",
        sa.Column("contact_phone", sa.String(64), nullable=True),
    )
    op.add_column(
        "supplier",
        sa.Column("address", sa.Text(), nullable=True),
    )
    op.add_column(
        "supplier",
        sa.Column("tax_id", sa.String(64), nullable=True),
    )
    op.add_column(
        "supplier",
        sa.Column("default_currency", sa.String(3), nullable=True),
    )
    op.add_column(
        "supplier",
        sa.Column("notes", sa.Text(), nullable=True),
    )
    op.alter_column(
        "supplier",
        "name",
        existing_type=sa.String(),
        type_=sa.String(255),
        existing_nullable=False,
    )
    op.create_index(op.f("ix_supplier_status"), "supplier", ["status"], unique=False)
    op.create_index(op.f("ix_supplier_code"), "supplier", ["code"], unique=False)


def downgrade() -> None:
    op.drop_index(op.f("ix_supplier_code"), table_name="supplier")
    op.drop_index(op.f("ix_supplier_status"), table_name="supplier")
    op.alter_column(
        "supplier",
        "name",
        existing_type=sa.String(255),
        type_=sa.String(),
        existing_nullable=False,
    )
    op.drop_column("supplier", "notes")
    op.drop_column("supplier", "default_currency")
    op.drop_column("supplier", "tax_id")
    op.drop_column("supplier", "address")
    op.drop_column("supplier", "contact_phone")
    op.drop_column("supplier", "contact_email")
    op.drop_column("supplier", "code")
    op.drop_column("supplier", "status")
