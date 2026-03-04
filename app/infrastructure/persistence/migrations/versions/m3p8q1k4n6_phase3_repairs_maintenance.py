"""phase3_repairs_maintenance

Revision ID: m3p8q1k4n6
Revises: l2n7o0j3m5
Create Date: 2026

"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = "m3p8q1k4n6"
down_revision: Union[str, Sequence[str], None] = "l2n7o0j3m5"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "spare_part",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("code", sa.String(64), nullable=False),
        sa.Column("name", sa.String(255), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("part_number", sa.String(128), nullable=True),
        sa.Column("category_id", sa.String(), nullable=True),
        sa.Column("unit_of_measure", sa.String(32), nullable=False),
        sa.Column("reorder_level", sa.Numeric(12, 4), nullable=True),
        sa.Column("quantity_on_hand", sa.Numeric(12, 4), nullable=False, server_default=sa.text("0")),
        sa.Column("branch_id", sa.String(), nullable=True),
        sa.Column("standard_cost_amount", sa.Numeric(18, 4), nullable=True),
        sa.Column("standard_cost_currency", sa.String(3), nullable=True),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.ForeignKeyConstraint(["category_id"], ["asset_category.id"], ondelete="SET NULL"),
        sa.ForeignKeyConstraint(["branch_id"], ["branch.id"], ondelete="SET NULL"),
    )
    op.create_index(op.f("ix_spare_part_code"), "spare_part", ["code"], unique=True)
    op.create_index(op.f("ix_spare_part_category_id"), "spare_part", ["category_id"], unique=False)
    op.create_index(op.f("ix_spare_part_branch_id"), "spare_part", ["branch_id"], unique=False)

    op.create_table(
        "fault_report",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("fault_number", sa.String(64), nullable=False),
        sa.Column("asset_id", sa.String(), nullable=False),
        sa.Column("reported_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("reported_by_user_id", sa.String(), nullable=True),
        sa.Column("reported_by_contact", sa.String(255), nullable=True),
        sa.Column("branch_id", sa.String(), nullable=True),
        sa.Column("title", sa.String(255), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("fault_type", sa.String(32), nullable=True),
        sa.Column("severity", sa.String(32), nullable=True),
        sa.Column("status", sa.String(32), nullable=False),
        sa.Column("resolved_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("closed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("resolution_notes", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("created_by", sa.String(255), nullable=True),
        sa.Column("updated_by", sa.String(255), nullable=True),
        sa.PrimaryKeyConstraint("id"),
        sa.ForeignKeyConstraint(["asset_id"], ["asset.id"], ondelete="RESTRICT"),
        sa.ForeignKeyConstraint(["reported_by_user_id"], ["users.id"], ondelete="SET NULL"),
        sa.ForeignKeyConstraint(["branch_id"], ["branch.id"], ondelete="SET NULL"),
    )
    op.create_index(op.f("ix_fault_report_fault_number"), "fault_report", ["fault_number"], unique=True)
    op.create_index(op.f("ix_fault_report_asset_id"), "fault_report", ["asset_id"], unique=False)
    op.create_index(op.f("ix_fault_report_reported_at"), "fault_report", ["reported_at"], unique=False)
    op.create_index(op.f("ix_fault_report_status"), "fault_report", ["status"], unique=False)

    op.create_table(
        "repair_order",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("repair_number", sa.String(64), nullable=False),
        sa.Column("asset_id", sa.String(), nullable=False),
        sa.Column("fault_report_id", sa.String(), nullable=True),
        sa.Column("repair_type", sa.String(32), nullable=False),
        sa.Column("status", sa.String(32), nullable=False),
        sa.Column("vendor_id", sa.String(), nullable=True),
        sa.Column("vendor_reference", sa.String(128), nullable=True),
        sa.Column("requested_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("approved_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("started_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("completed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("estimated_cost_amount", sa.Numeric(18, 4), nullable=True),
        sa.Column("estimated_cost_currency", sa.String(3), nullable=True),
        sa.Column("actual_cost_amount", sa.Numeric(18, 4), nullable=True),
        sa.Column("actual_cost_currency", sa.String(3), nullable=True),
        sa.Column("branch_id", sa.String(), nullable=True),
        sa.Column("notes", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("created_by", sa.String(255), nullable=True),
        sa.Column("updated_by", sa.String(255), nullable=True),
        sa.PrimaryKeyConstraint("id"),
        sa.ForeignKeyConstraint(["asset_id"], ["asset.id"], ondelete="RESTRICT"),
        sa.ForeignKeyConstraint(["fault_report_id"], ["fault_report.id"], ondelete="SET NULL"),
        sa.ForeignKeyConstraint(["vendor_id"], ["vendor.id"], ondelete="SET NULL"),
        sa.ForeignKeyConstraint(["branch_id"], ["branch.id"], ondelete="SET NULL"),
    )
    op.create_index(op.f("ix_repair_order_repair_number"), "repair_order", ["repair_number"], unique=True)
    op.create_index(op.f("ix_repair_order_asset_id"), "repair_order", ["asset_id"], unique=False)
    op.create_index(op.f("ix_repair_order_status"), "repair_order", ["status"], unique=False)
    op.create_index(op.f("ix_repair_order_requested_at"), "repair_order", ["requested_at"], unique=False)

    op.create_table(
        "repair_order_status_history",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("repair_order_id", sa.String(), nullable=False),
        sa.Column("from_status", sa.String(32), nullable=True),
        sa.Column("to_status", sa.String(32), nullable=False),
        sa.Column("effective_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("changed_by", sa.String(255), nullable=True),
        sa.Column("notes", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.ForeignKeyConstraint(["repair_order_id"], ["repair_order.id"], ondelete="CASCADE"),
    )
    op.create_index(
        op.f("ix_repair_order_status_history_repair_order_id"),
        "repair_order_status_history",
        ["repair_order_id"],
        unique=False,
    )

    op.create_table(
        "repair_spare_part_usage",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("repair_order_id", sa.String(), nullable=False),
        sa.Column("spare_part_id", sa.String(), nullable=False),
        sa.Column("quantity", sa.Numeric(12, 4), nullable=False),
        sa.Column("unit_cost_amount", sa.Numeric(18, 4), nullable=True),
        sa.Column("unit_cost_currency", sa.String(3), nullable=True),
        sa.Column("total_cost_amount", sa.Numeric(18, 4), nullable=True),
        sa.Column("notes", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.ForeignKeyConstraint(["repair_order_id"], ["repair_order.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["spare_part_id"], ["spare_part.id"], ondelete="RESTRICT"),
    )
    op.create_index(
        op.f("ix_repair_spare_part_usage_repair_order_id"),
        "repair_spare_part_usage",
        ["repair_order_id"],
        unique=False,
    )

    op.create_table(
        "spare_part_movement",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("spare_part_id", sa.String(), nullable=False),
        sa.Column("movement_type", sa.String(32), nullable=False),
        sa.Column("quantity", sa.Numeric(12, 4), nullable=False),
        sa.Column("from_branch_id", sa.String(), nullable=True),
        sa.Column("to_branch_id", sa.String(), nullable=True),
        sa.Column("repair_order_id", sa.String(), nullable=True),
        sa.Column("reference_doc", sa.String(128), nullable=True),
        sa.Column("movement_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("created_by", sa.String(255), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.ForeignKeyConstraint(["spare_part_id"], ["spare_part.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["from_branch_id"], ["branch.id"], ondelete="SET NULL"),
        sa.ForeignKeyConstraint(["to_branch_id"], ["branch.id"], ondelete="SET NULL"),
        sa.ForeignKeyConstraint(["repair_order_id"], ["repair_order.id"], ondelete="SET NULL"),
    )
    op.create_index(
        op.f("ix_spare_part_movement_spare_part_id"),
        "spare_part_movement",
        ["spare_part_id"],
        unique=False,
    )
    op.create_index(
        op.f("ix_spare_part_movement_movement_at"),
        "spare_part_movement",
        ["movement_at"],
        unique=False,
    )

    op.create_table(
        "warranty",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("asset_id", sa.String(), nullable=False),
        sa.Column("vendor_id", sa.String(), nullable=True),
        sa.Column("warranty_type", sa.String(32), nullable=True),
        sa.Column("start_date", sa.Date(), nullable=False),
        sa.Column("end_date", sa.Date(), nullable=False),
        sa.Column("status", sa.String(32), nullable=False),
        sa.Column("reference_number", sa.String(128), nullable=True),
        sa.Column("terms", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.ForeignKeyConstraint(["asset_id"], ["asset.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["vendor_id"], ["vendor.id"], ondelete="SET NULL"),
    )
    op.create_index(op.f("ix_warranty_asset_id"), "warranty", ["asset_id"], unique=False)
    op.create_index(op.f("ix_warranty_start_date"), "warranty", ["start_date"], unique=False)
    op.create_index(op.f("ix_warranty_end_date"), "warranty", ["end_date"], unique=False)


def downgrade() -> None:
    op.drop_index(op.f("ix_warranty_end_date"), table_name="warranty")
    op.drop_index(op.f("ix_warranty_start_date"), table_name="warranty")
    op.drop_index(op.f("ix_warranty_asset_id"), table_name="warranty")
    op.drop_table("warranty")
    op.drop_index(op.f("ix_spare_part_movement_movement_at"), table_name="spare_part_movement")
    op.drop_index(op.f("ix_spare_part_movement_spare_part_id"), table_name="spare_part_movement")
    op.drop_table("spare_part_movement")
    op.drop_index(op.f("ix_repair_spare_part_usage_repair_order_id"), table_name="repair_spare_part_usage")
    op.drop_table("repair_spare_part_usage")
    op.drop_index(
        op.f("ix_repair_order_status_history_repair_order_id"),
        table_name="repair_order_status_history",
    )
    op.drop_table("repair_order_status_history")
    op.drop_index(op.f("ix_repair_order_requested_at"), table_name="repair_order")
    op.drop_index(op.f("ix_repair_order_status"), table_name="repair_order")
    op.drop_index(op.f("ix_repair_order_asset_id"), table_name="repair_order")
    op.drop_index(op.f("ix_repair_order_repair_number"), table_name="repair_order")
    op.drop_table("repair_order")
    op.drop_index(op.f("ix_fault_report_status"), table_name="fault_report")
    op.drop_index(op.f("ix_fault_report_reported_at"), table_name="fault_report")
    op.drop_index(op.f("ix_fault_report_asset_id"), table_name="fault_report")
    op.drop_index(op.f("ix_fault_report_fault_number"), table_name="fault_report")
    op.drop_table("fault_report")
    op.drop_index(op.f("ix_spare_part_branch_id"), table_name="spare_part")
    op.drop_index(op.f("ix_spare_part_category_id"), table_name="spare_part")
    op.drop_index(op.f("ix_spare_part_code"), table_name="spare_part")
    op.drop_table("spare_part")
