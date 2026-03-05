"""add_enterprise_asset_governance_tables

Revision ID: j0l5m8h1k3
Revises: i9k4l7g0h1j2
Create Date: 2026

"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = "j0l5m8h1k3"
down_revision: Union[str, Sequence[str], None] = "i9k4l7g0h1j2"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "branch",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("code", sa.String(32), nullable=False),
        sa.Column("name", sa.String(255), nullable=False),
        sa.Column("short_name", sa.String(64), nullable=True),
        sa.Column("address_line_1", sa.String(255), nullable=True),
        sa.Column("address_line_2", sa.String(255), nullable=True),
        sa.Column("city", sa.String(100), nullable=True),
        sa.Column("state_region", sa.String(100), nullable=True),
        sa.Column("postal_code", sa.String(20), nullable=True),
        sa.Column("country_iso", sa.String(3), nullable=True),
        sa.Column("timezone", sa.String(64), nullable=True),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("cost_center_code", sa.String(64), nullable=True),
        sa.Column("gl_location_code", sa.String(64), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(op.f("ix_branch_code"), "branch", ["code"], unique=True)

    op.create_table(
        "currency",
        sa.Column("code", sa.String(3), nullable=False),
        sa.Column("name", sa.String(64), nullable=False),
        sa.Column("symbol", sa.String(8), nullable=True),
        sa.Column("decimal_places", sa.SmallInteger(), nullable=False, server_default=sa.text("2")),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.PrimaryKeyConstraint("code"),
    )

    op.create_table(
        "asset_category",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("code", sa.String(32), nullable=False),
        sa.Column("name", sa.String(255), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("parent_id", sa.String(), nullable=True),
        sa.Column("asset_type", sa.String(32), nullable=False),
        sa.Column("is_taggable", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("requires_serial", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column("default_depreciation_method", sa.String(32), nullable=True),
        sa.Column("default_useful_life_years", sa.Numeric(5, 2), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.ForeignKeyConstraint(["parent_id"], ["asset_category.id"], ondelete="SET NULL"),
    )
    op.create_index(op.f("ix_asset_category_code"), "asset_category", ["code"], unique=True)
    op.create_index(op.f("ix_asset_category_parent_id"), "asset_category", ["parent_id"], unique=False)

    op.create_table(
        "cost_center",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("code", sa.String(32), nullable=False),
        sa.Column("name", sa.String(255), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("parent_id", sa.String(), nullable=True),
        sa.Column("branch_id", sa.String(), nullable=True),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("gl_code", sa.String(64), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.ForeignKeyConstraint(["parent_id"], ["cost_center.id"], ondelete="SET NULL"),
        sa.ForeignKeyConstraint(["branch_id"], ["branch.id"], ondelete="SET NULL"),
    )
    op.create_index(op.f("ix_cost_center_code"), "cost_center", ["code"], unique=True)
    op.create_index(op.f("ix_cost_center_branch_id"), "cost_center", ["branch_id"], unique=False)

    op.create_table(
        "tag_scheme",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("code", sa.String(32), nullable=False),
        sa.Column("name", sa.String(255), nullable=False),
        sa.Column("format_pattern", sa.String(128), nullable=True),
        sa.Column("prefix", sa.String(16), nullable=True),
        sa.Column("length_min", sa.SmallInteger(), nullable=True),
        sa.Column("length_max", sa.SmallInteger(), nullable=True),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(op.f("ix_tag_scheme_code"), "tag_scheme", ["code"], unique=True)

    op.create_table(
        "asset",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("asset_number", sa.String(64), nullable=False),
        sa.Column("secondary_tag", sa.String(64), nullable=True),
        sa.Column("serial_number", sa.String(128), nullable=True),
        sa.Column("category_id", sa.String(), nullable=False),
        sa.Column("name", sa.String(255), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("model", sa.String(255), nullable=True),
        sa.Column("manufacturer", sa.String(255), nullable=True),
        sa.Column("status", sa.String(32), nullable=False),
        sa.Column("condition", sa.String(32), nullable=True),
        sa.Column("tag_scheme_id", sa.String(), nullable=True),
        sa.Column("lpo_id", sa.String(), nullable=True),
        sa.Column("supplier_id", sa.String(), nullable=True),
        sa.Column("purchase_price_amount", sa.Numeric(18, 4), nullable=True),
        sa.Column("purchase_price_currency", sa.String(3), nullable=True),
        sa.Column("purchase_date", sa.DateTime(timezone=True), nullable=True),
        sa.Column("received_date", sa.DateTime(timezone=True), nullable=True),
        sa.Column("commissioned_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("retired_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("disposed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("disposal_method", sa.String(32), nullable=True),
        sa.Column("disposal_reference", sa.String(128), nullable=True),
        sa.Column("current_book_value_amount", sa.Numeric(18, 4), nullable=True),
        sa.Column("current_book_value_currency", sa.String(3), nullable=True),
        sa.Column("last_valuation_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("branch_id", sa.String(), nullable=True),
        sa.Column("cost_center_id", sa.String(), nullable=True),
        sa.Column("custodian_user_id", sa.String(), nullable=True),
        sa.Column("accountable_user_id", sa.String(), nullable=True),
        sa.Column("owning_branch_id", sa.String(), nullable=True),
        sa.Column("parent_asset_id", sa.String(), nullable=True),
        sa.Column("is_component", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column("notes", sa.Text(), nullable=True),
        sa.Column("soft_deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.ForeignKeyConstraint(["category_id"], ["asset_category.id"], ondelete="RESTRICT"),
        sa.ForeignKeyConstraint(["tag_scheme_id"], ["tag_scheme.id"], ondelete="SET NULL"),
        sa.ForeignKeyConstraint(["lpo_id"], ["lpo.id"], ondelete="SET NULL"),
        sa.ForeignKeyConstraint(["supplier_id"], ["supplier.id"], ondelete="SET NULL"),
        sa.ForeignKeyConstraint(["branch_id"], ["branch.id"], ondelete="SET NULL"),
        sa.ForeignKeyConstraint(["cost_center_id"], ["cost_center.id"], ondelete="SET NULL"),
        sa.ForeignKeyConstraint(["custodian_user_id"], ["users.id"], ondelete="SET NULL"),
        sa.ForeignKeyConstraint(["accountable_user_id"], ["users.id"], ondelete="SET NULL"),
        sa.ForeignKeyConstraint(["owning_branch_id"], ["branch.id"], ondelete="SET NULL"),
        sa.ForeignKeyConstraint(["parent_asset_id"], ["asset.id"], ondelete="SET NULL"),
    )
    op.create_index(op.f("ix_asset_asset_number"), "asset", ["asset_number"], unique=True)
    op.create_index(op.f("ix_asset_category_id"), "asset", ["category_id"], unique=False)
    op.create_index(op.f("ix_asset_status"), "asset", ["status"], unique=False)
    op.create_index(op.f("ix_asset_branch_id"), "asset", ["branch_id"], unique=False)
    op.create_index(op.f("ix_asset_soft_deleted_at"), "asset", ["soft_deleted_at"], unique=False)

    op.create_table(
        "asset_status_history",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("asset_id", sa.String(), nullable=False),
        sa.Column("from_status", sa.String(32), nullable=True),
        sa.Column("to_status", sa.String(32), nullable=False),
        sa.Column("effective_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("reason_code", sa.String(32), nullable=True),
        sa.Column("reason_notes", sa.Text(), nullable=True),
        sa.Column("changed_by", sa.String(255), nullable=True),
        sa.PrimaryKeyConstraint("id"),
        sa.ForeignKeyConstraint(["asset_id"], ["asset.id"], ondelete="CASCADE"),
    )
    op.create_index(op.f("ix_asset_status_history_asset_id"), "asset_status_history", ["asset_id"], unique=False)
    op.create_index(op.f("ix_asset_status_history_to_status"), "asset_status_history", ["to_status"], unique=False)

    op.create_table(
        "asset_assignment_history",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("asset_id", sa.String(), nullable=False),
        sa.Column("assignment_type", sa.String(32), nullable=False),
        sa.Column("user_id", sa.String(), nullable=True),
        sa.Column("branch_id", sa.String(), nullable=True),
        sa.Column("cost_center_id", sa.String(), nullable=True),
        sa.Column("assigned_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("unassigned_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("assigned_by", sa.String(255), nullable=True),
        sa.Column("notes", sa.Text(), nullable=True),
        sa.PrimaryKeyConstraint("id"),
        sa.ForeignKeyConstraint(["asset_id"], ["asset.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["user_id"], ["users.id"], ondelete="SET NULL"),
        sa.ForeignKeyConstraint(["branch_id"], ["branch.id"], ondelete="SET NULL"),
        sa.ForeignKeyConstraint(["cost_center_id"], ["cost_center.id"], ondelete="SET NULL"),
    )
    op.create_index(op.f("ix_asset_assignment_history_asset_id"), "asset_assignment_history", ["asset_id"], unique=False)
    op.create_index(op.f("ix_asset_assignment_history_assigned_at"), "asset_assignment_history", ["assigned_at"], unique=False)


def downgrade() -> None:
    op.drop_index(op.f("ix_asset_assignment_history_assigned_at"), table_name="asset_assignment_history")
    op.drop_index(op.f("ix_asset_assignment_history_asset_id"), table_name="asset_assignment_history")
    op.drop_table("asset_assignment_history")
    op.drop_index(op.f("ix_asset_status_history_to_status"), table_name="asset_status_history")
    op.drop_index(op.f("ix_asset_status_history_asset_id"), table_name="asset_status_history")
    op.drop_table("asset_status_history")
    op.drop_index(op.f("ix_asset_soft_deleted_at"), table_name="asset")
    op.drop_index(op.f("ix_asset_branch_id"), table_name="asset")
    op.drop_index(op.f("ix_asset_status"), table_name="asset")
    op.drop_index(op.f("ix_asset_category_id"), table_name="asset")
    op.drop_index(op.f("ix_asset_asset_number"), table_name="asset")
    op.drop_table("asset")
    op.drop_index(op.f("ix_tag_scheme_code"), table_name="tag_scheme")
    op.drop_table("tag_scheme")
    op.drop_index(op.f("ix_cost_center_branch_id"), table_name="cost_center")
    op.drop_index(op.f("ix_cost_center_code"), table_name="cost_center")
    op.drop_table("cost_center")
    op.drop_index(op.f("ix_asset_category_parent_id"), table_name="asset_category")
    op.drop_index(op.f("ix_asset_category_code"), table_name="asset_category")
    op.drop_table("asset_category")
    op.drop_table("currency")
    op.drop_index(op.f("ix_branch_code"), table_name="branch")
    op.drop_table("branch")
