"""phase1_vendor_and_asset_fields

Revision ID: k1m6n9i2l4
Revises: j0l5m8h1k3
Create Date: 2026

"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision: str = "k1m6n9i2l4"
down_revision: Union[str, Sequence[str], None] = "j0l5m8h1k3"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "vendor",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("code", sa.String(32), nullable=False),
        sa.Column("legal_name", sa.String(255), nullable=False),
        sa.Column("display_name", sa.String(255), nullable=True),
        sa.Column("vendor_type", sa.String(32), nullable=False),
        sa.Column("tax_id", sa.String(64), nullable=True),
        sa.Column("registration_number", sa.String(64), nullable=True),
        sa.Column("address_line_1", sa.String(255), nullable=True),
        sa.Column("address_line_2", sa.String(255), nullable=True),
        sa.Column("city", sa.String(100), nullable=True),
        sa.Column("state_region", sa.String(100), nullable=True),
        sa.Column("postal_code", sa.String(20), nullable=True),
        sa.Column("country_iso", sa.String(3), nullable=True),
        sa.Column("primary_contact_name", sa.String(255), nullable=True),
        sa.Column("primary_contact_email", sa.String(255), nullable=True),
        sa.Column("primary_contact_phone", sa.String(64), nullable=True),
        sa.Column("payment_terms_days", sa.Integer(), nullable=True),
        sa.Column("default_currency", sa.String(3), nullable=True),
        sa.Column("bank_account_iban", sa.String(64), nullable=True),
        sa.Column("bank_account_swift", sa.String(32), nullable=True),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("notes", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("created_by", sa.String(255), nullable=True),
        sa.Column("updated_by", sa.String(255), nullable=True),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(op.f("ix_vendor_code"), "vendor", ["code"], unique=True)
    op.create_index(op.f("ix_vendor_vendor_type"), "vendor", ["vendor_type"], unique=False)

    op.add_column("asset", sa.Column("custom_attributes", postgresql.JSONB(astext_type=sa.Text()), nullable=True))
    op.add_column("asset", sa.Column("created_by", sa.String(255), nullable=True))
    op.add_column("asset", sa.Column("updated_by", sa.String(255), nullable=True))


def downgrade() -> None:
    op.drop_column("asset", "updated_by")
    op.drop_column("asset", "created_by")
    op.drop_column("asset", "custom_attributes")
    op.drop_index(op.f("ix_vendor_vendor_type"), table_name="vendor")
    op.drop_index(op.f("ix_vendor_code"), table_name="vendor")
    op.drop_table("vendor")
