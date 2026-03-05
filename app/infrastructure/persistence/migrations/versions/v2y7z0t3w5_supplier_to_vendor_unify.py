"""Unify supplier and vendor: migrate Supplier -> Vendor, use vendor_id everywhere.

Revision ID: v2y7z0t3w5
Revises: u1x6y9s2v4
Create Date: 2026

- Adds vendor_id to lpo, quotation, asset.
- For each Supplier, creates a Vendor (vendor_type=SUPPLIER).
- Backfills vendor_id on lpo, quotation, asset.
- Drops supplier_id and supplier table.
"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = "v2y7z0t3w5"
down_revision: Union[str, Sequence[str], None] = "u1x6y9s2v4"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # 1. Add nullable vendor_id to lpo, quotation, asset
    op.add_column(
        "lpo",
        sa.Column("vendor_id", sa.String(), nullable=True),
    )
    op.add_column(
        "quotation",
        sa.Column("vendor_id", sa.String(), nullable=True),
    )
    op.add_column(
        "asset",
        sa.Column("vendor_id", sa.String(), nullable=True),
    )

    # 2. Data migration: Supplier -> Vendor, then backfill vendor_id
    conn = op.get_bind()
    from app.shared.utils.generators import generate_cuid

    suppliers = conn.execute(
        sa.text(
            "SELECT id, name, status, code, contact_email, contact_phone, "
            "address, tax_id, default_currency, notes FROM supplier"
        )
    ).fetchall()

    for row in suppliers:
        sid, name, status, code, contact_email, contact_phone, address, tax_id, default_currency, notes = row
        vid = generate_cuid()
        # Vendor code must be unique; use SUP-<supplier_id> to avoid collisions
        vendor_code = f"SUP-{sid}"[:32] if sid else f"SUP-{vid}"[:32]
        is_active = (status or "").lower() == "active"
        conn.execute(
            sa.text("""
                INSERT INTO vendor (
                    id, code, legal_name, display_name, vendor_type,
                    tax_id, address_line_1, primary_contact_email, primary_contact_phone,
                    default_currency, notes, is_active, created_at, updated_at
                ) VALUES (
                    :id, :code, :legal_name, :display_name, 'supplier',
                    :tax_id, :address_line_1, :contact_email, :contact_phone,
                    :default_currency, :notes, :is_active, now(), now()
                )
            """),
            {
                "id": vid,
                "code": vendor_code[:32],
                "legal_name": (name or "")[:255],
                "display_name": (name or "")[:255],
                "tax_id": tax_id,
                "address_line_1": (address or "")[:255] if address else None,
                "contact_email": contact_email,
                "contact_phone": contact_phone,
                "default_currency": default_currency,
                "notes": notes,
                "is_active": is_active,
            },
        )
        conn.execute(
            sa.text("UPDATE lpo SET vendor_id = :vid WHERE supplier_id = :sid"),
            {"vid": vid, "sid": sid},
        )
        conn.execute(
            sa.text("UPDATE quotation SET vendor_id = :vid WHERE supplier_id = :sid"),
            {"vid": vid, "sid": sid},
        )
        conn.execute(
            sa.text("UPDATE asset SET vendor_id = :vid WHERE supplier_id = :sid"),
            {"vid": vid, "sid": sid},
        )

    # 3. Make vendor_id NOT NULL on lpo and quotation
    op.alter_column(
        "lpo",
        "vendor_id",
        existing_type=sa.String(),
        nullable=False,
    )
    op.alter_column(
        "quotation",
        "vendor_id",
        existing_type=sa.String(),
        nullable=False,
    )

    # 4. Create FKs and indexes for vendor_id
    op.create_foreign_key(
        "fk_lpo_vendor_id",
        "lpo", "vendor",
        ["vendor_id"], ["id"],
        ondelete="RESTRICT",
    )
    op.create_index("ix_lpo_vendor_id", "lpo", ["vendor_id"], unique=False)
    op.create_foreign_key(
        "fk_quotation_vendor_id",
        "quotation", "vendor",
        ["vendor_id"], ["id"],
        ondelete="RESTRICT",
    )
    op.create_index("ix_quotation_vendor_id", "quotation", ["vendor_id"], unique=False)
    op.create_foreign_key(
        "fk_asset_vendor_id",
        "asset", "vendor",
        ["vendor_id"], ["id"],
        ondelete="SET NULL",
    )
    op.create_index("ix_asset_vendor_id", "asset", ["vendor_id"], unique=False)

    # 5. Drop supplier_id from lpo, quotation, asset
    op.drop_constraint("lpo_supplier_id_fkey", "lpo", type_="foreignkey")
    op.drop_index("ix_lpo_supplier_id", table_name="lpo", if_exists=True)
    op.drop_column("lpo", "supplier_id")

    op.drop_constraint("quotation_supplier_id_fkey", "quotation", type_="foreignkey")
    op.drop_index("ix_quotation_supplier_id", table_name="quotation", if_exists=True)
    op.drop_column("quotation", "supplier_id")

    # Asset may not have had an explicit ix_asset_supplier_id (j0l5m8h1k3 did not create it)
    op.drop_constraint("asset_supplier_id_fkey", "asset", type_="foreignkey")
    op.drop_index("ix_asset_supplier_id", table_name="asset", if_exists=True)
    op.drop_column("asset", "supplier_id")

    # 6. Drop supplier table
    op.drop_table("supplier")


def downgrade() -> None:
    # Recreate supplier table and columns; we cannot restore supplier data from vendor
    # without a deterministic mapping, so downgrade only restores schema.
    op.create_table(
        "supplier",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("name", sa.String(255), nullable=False),
        sa.Column("status", sa.String(32), nullable=False, server_default=sa.text("'active'")),
        sa.Column("code", sa.String(64), nullable=True),
        sa.Column("contact_email", sa.String(255), nullable=True),
        sa.Column("contact_phone", sa.String(64), nullable=True),
        sa.Column("address", sa.Text(), nullable=True),
        sa.Column("tax_id", sa.String(64), nullable=True),
        sa.Column("default_currency", sa.String(3), nullable=True),
        sa.Column("notes", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_supplier_code", "supplier", ["code"], unique=False)
    op.create_index("ix_supplier_status", "supplier", ["status"], unique=False)

    op.add_column("lpo", sa.Column("supplier_id", sa.String(), nullable=True))
    op.add_column("quotation", sa.Column("supplier_id", sa.String(), nullable=True))
    op.add_column("asset", sa.Column("supplier_id", sa.String(), nullable=True))

    op.drop_constraint("fk_asset_vendor_id", "asset", type_="foreignkey")
    op.drop_index("ix_asset_vendor_id", table_name="asset")
    op.drop_column("asset", "vendor_id")

    op.drop_constraint("fk_quotation_vendor_id", "quotation", type_="foreignkey")
    op.drop_index("ix_quotation_vendor_id", table_name="quotation")
    op.drop_column("quotation", "vendor_id")

    op.drop_constraint("fk_lpo_vendor_id", "lpo", type_="foreignkey")
    op.drop_index("ix_lpo_vendor_id", table_name="lpo")
    op.drop_column("lpo", "vendor_id")

    op.create_foreign_key("lpo_supplier_id_fkey", "lpo", "supplier", ["supplier_id"], ["id"], ondelete="RESTRICT")
    op.create_index("ix_lpo_supplier_id", "lpo", ["supplier_id"], unique=False)
    op.create_foreign_key("quotation_supplier_id_fkey", "quotation", "supplier", ["supplier_id"], ["id"], ondelete="RESTRICT")
    op.create_index("ix_quotation_supplier_id", "quotation", ["supplier_id"], unique=False)
    op.create_foreign_key("asset_supplier_id_fkey", "asset", "supplier", ["supplier_id"], ["id"], ondelete="SET NULL")
    op.create_index("ix_asset_supplier_id", "asset", ["supplier_id"], unique=False)
