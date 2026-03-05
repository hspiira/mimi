"""phase7_governance_compliance

Revision ID: u1x6y9s2v4
Revises: t0w5x8r1u3
Create Date: 2026

"""
from typing import Sequence, Union

import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import JSONB
from alembic import op

revision: str = "u1x6y9s2v4"
down_revision: Union[str, Sequence[str], None] = "t0w5x8r1u3"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "compliance_check",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("check_type", sa.String(64), nullable=False),
        sa.Column("check_name", sa.String(255), nullable=False),
        sa.Column("entity_type", sa.String(64), nullable=True),
        sa.Column("entity_id", sa.String(), nullable=True),
        sa.Column(
            "performed_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column("result", sa.String(32), nullable=False),
        sa.Column("details", JSONB(), nullable=True),
        sa.Column("created_by", sa.String(255), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_compliance_check_check_type", "compliance_check", ["check_type"], unique=False)
    op.create_index("ix_compliance_check_entity_id", "compliance_check", ["entity_id"], unique=False)
    op.create_index("ix_compliance_check_performed_at", "compliance_check", ["performed_at"], unique=False)

    op.create_table(
        "vendor_contract",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("contract_number", sa.String(64), nullable=False),
        sa.Column("vendor_id", sa.String(), nullable=False),
        sa.Column("contract_type", sa.String(32), nullable=False),
        sa.Column("start_date", sa.Date(), nullable=False),
        sa.Column("end_date", sa.Date(), nullable=False),
        sa.Column("status", sa.String(32), nullable=False),
        sa.Column("document_ref", sa.String(255), nullable=True),
        sa.Column("notes", sa.Text(), nullable=True),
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
        sa.ForeignKeyConstraint(["vendor_id"], ["vendor.id"], ondelete="RESTRICT"),
    )
    op.create_index("ix_vendor_contract_contract_number", "vendor_contract", ["contract_number"], unique=True)
    op.create_index("ix_vendor_contract_vendor_id", "vendor_contract", ["vendor_id"], unique=False)
    op.create_index("ix_vendor_contract_start_date", "vendor_contract", ["start_date"], unique=False)
    op.create_index("ix_vendor_contract_end_date", "vendor_contract", ["end_date"], unique=False)

    op.create_table(
        "vendor_sla",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("vendor_contract_id", sa.String(), nullable=False),
        sa.Column("sla_type", sa.String(32), nullable=False),
        sa.Column("target_minutes", sa.Integer(), nullable=True),
        sa.Column("severity_level", sa.String(32), nullable=True),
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
        sa.ForeignKeyConstraint(["vendor_contract_id"], ["vendor_contract.id"], ondelete="CASCADE"),
    )
    op.create_index("ix_vendor_sla_vendor_contract_id", "vendor_sla", ["vendor_contract_id"], unique=False)

    op.create_table(
        "vendor_sla_instance",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("vendor_sla_id", sa.String(), nullable=False),
        sa.Column("repair_order_id", sa.String(), nullable=True),
        sa.Column(
            "started_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column("due_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("completed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("status", sa.String(32), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.ForeignKeyConstraint(["vendor_sla_id"], ["vendor_sla.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["repair_order_id"], ["repair_order.id"], ondelete="SET NULL"),
    )
    op.create_index("ix_vendor_sla_instance_vendor_sla_id", "vendor_sla_instance", ["vendor_sla_id"], unique=False)
    op.create_index("ix_vendor_sla_instance_repair_order_id", "vendor_sla_instance", ["repair_order_id"], unique=False)
    op.create_index("ix_vendor_sla_instance_started_at", "vendor_sla_instance", ["started_at"], unique=False)
    op.create_index("ix_vendor_sla_instance_due_at", "vendor_sla_instance", ["due_at"], unique=False)
    op.create_index("ix_vendor_sla_instance_status", "vendor_sla_instance", ["status"], unique=False)

    op.create_table(
        "vendor_performance_metric",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("vendor_id", sa.String(), nullable=False),
        sa.Column("metric_type", sa.String(32), nullable=False),
        sa.Column("period_start", sa.Date(), nullable=False),
        sa.Column("period_end", sa.Date(), nullable=False),
        sa.Column("value", sa.Numeric(12, 4), nullable=True),
        sa.Column("count_met", sa.Integer(), nullable=True),
        sa.Column("count_total", sa.Integer(), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.ForeignKeyConstraint(["vendor_id"], ["vendor.id"], ondelete="RESTRICT"),
    )
    op.create_index("ix_vendor_performance_metric_vendor_id", "vendor_performance_metric", ["vendor_id"], unique=False)
    op.create_index("ix_vendor_performance_metric_metric_type", "vendor_performance_metric", ["metric_type"], unique=False)
    op.create_index("ix_vendor_performance_metric_period_start", "vendor_performance_metric", ["period_start"], unique=False)
    op.create_index("ix_vendor_performance_metric_period_end", "vendor_performance_metric", ["period_end"], unique=False)


def downgrade() -> None:
    op.drop_index("ix_vendor_performance_metric_period_end", table_name="vendor_performance_metric")
    op.drop_index("ix_vendor_performance_metric_period_start", table_name="vendor_performance_metric")
    op.drop_index("ix_vendor_performance_metric_metric_type", table_name="vendor_performance_metric")
    op.drop_index("ix_vendor_performance_metric_vendor_id", table_name="vendor_performance_metric")
    op.drop_table("vendor_performance_metric")

    op.drop_index("ix_vendor_sla_instance_status", table_name="vendor_sla_instance")
    op.drop_index("ix_vendor_sla_instance_due_at", table_name="vendor_sla_instance")
    op.drop_index("ix_vendor_sla_instance_started_at", table_name="vendor_sla_instance")
    op.drop_index("ix_vendor_sla_instance_repair_order_id", table_name="vendor_sla_instance")
    op.drop_index("ix_vendor_sla_instance_vendor_sla_id", table_name="vendor_sla_instance")
    op.drop_table("vendor_sla_instance")

    op.drop_index("ix_vendor_sla_vendor_contract_id", table_name="vendor_sla")
    op.drop_table("vendor_sla")

    op.drop_index("ix_vendor_contract_end_date", table_name="vendor_contract")
    op.drop_index("ix_vendor_contract_start_date", table_name="vendor_contract")
    op.drop_index("ix_vendor_contract_vendor_id", table_name="vendor_contract")
    op.drop_index("ix_vendor_contract_contract_number", table_name="vendor_contract")
    op.drop_table("vendor_contract")

    op.drop_index("ix_compliance_check_performed_at", table_name="compliance_check")
    op.drop_index("ix_compliance_check_entity_id", table_name="compliance_check")
    op.drop_index("ix_compliance_check_check_type", table_name="compliance_check")
    op.drop_table("compliance_check")
