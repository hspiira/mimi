"""phase5_insurance

Revision ID: s9v4w7q0t2
Revises: r8u3v6p9s1
Create Date: 2026

"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = "s9v4w7q0t2"
down_revision: Union[str, Sequence[str], None] = "r8u3v6p9s1"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "insurance_policy",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("policy_number", sa.String(64), nullable=False),
        sa.Column("insurer_vendor_id", sa.String(), nullable=False),
        sa.Column("policy_type", sa.String(32), nullable=False),
        sa.Column("start_date", sa.Date(), nullable=False),
        sa.Column("end_date", sa.Date(), nullable=False),
        sa.Column("total_sum_insured_amount", sa.Numeric(18, 4), nullable=True),
        sa.Column("total_sum_insured_currency", sa.String(3), nullable=True),
        sa.Column("premium_amount", sa.Numeric(18, 4), nullable=True),
        sa.Column("premium_currency", sa.String(3), nullable=True),
        sa.Column("deductible_amount", sa.Numeric(18, 4), nullable=True),
        sa.Column("status", sa.String(32), nullable=False),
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
            ["insurer_vendor_id"],
            ["vendor.id"],
            ondelete="RESTRICT",
        ),
    )
    op.create_index(
        op.f("ix_insurance_policy_policy_number"),
        "insurance_policy",
        ["policy_number"],
        unique=True,
    )
    op.create_index(
        op.f("ix_insurance_policy_insurer_vendor_id"),
        "insurance_policy",
        ["insurer_vendor_id"],
        unique=False,
    )
    op.create_index(
        op.f("ix_insurance_policy_start_date"),
        "insurance_policy",
        ["start_date"],
        unique=False,
    )
    op.create_index(
        op.f("ix_insurance_policy_end_date"),
        "insurance_policy",
        ["end_date"],
        unique=False,
    )

    op.create_table(
        "insurance_policy_asset",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("insurance_policy_id", sa.String(), nullable=False),
        sa.Column("asset_id", sa.String(), nullable=True),
        sa.Column("asset_category_id", sa.String(), nullable=True),
        sa.Column("sum_insured_amount", sa.Numeric(18, 4), nullable=True),
        sa.Column("sum_insured_currency", sa.String(3), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.ForeignKeyConstraint(
            ["insurance_policy_id"],
            ["insurance_policy.id"],
            ondelete="CASCADE",
        ),
        sa.ForeignKeyConstraint(
            ["asset_id"],
            ["asset.id"],
            ondelete="SET NULL",
        ),
        sa.ForeignKeyConstraint(
            ["asset_category_id"],
            ["asset_category.id"],
            ondelete="SET NULL",
        ),
    )
    op.create_index(
        op.f("ix_insurance_policy_asset_insurance_policy_id"),
        "insurance_policy_asset",
        ["insurance_policy_id"],
        unique=False,
    )

    op.create_table(
        "insurance_endorsement",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("insurance_policy_id", sa.String(), nullable=False),
        sa.Column("endorsement_number", sa.String(64), nullable=False),
        sa.Column("effective_date", sa.Date(), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("change_type", sa.String(32), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column("created_by", sa.String(255), nullable=True),
        sa.PrimaryKeyConstraint("id"),
        sa.ForeignKeyConstraint(
            ["insurance_policy_id"],
            ["insurance_policy.id"],
            ondelete="CASCADE",
        ),
    )
    op.create_index(
        op.f("ix_insurance_endorsement_insurance_policy_id"),
        "insurance_endorsement",
        ["insurance_policy_id"],
        unique=False,
    )
    op.create_index(
        op.f("ix_insurance_endorsement_effective_date"),
        "insurance_endorsement",
        ["effective_date"],
        unique=False,
    )

    op.create_table(
        "insurance_claim",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("claim_number", sa.String(64), nullable=False),
        sa.Column("insurance_policy_id", sa.String(), nullable=False),
        sa.Column("asset_id", sa.String(), nullable=True),
        sa.Column("claim_type", sa.String(32), nullable=False),
        sa.Column("incident_date", sa.Date(), nullable=True),
        sa.Column("incident_description", sa.Text(), nullable=True),
        sa.Column("reported_to_insurer_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("status", sa.String(32), nullable=False),
        sa.Column("claimed_amount", sa.Numeric(18, 4), nullable=True),
        sa.Column("claimed_currency", sa.String(3), nullable=True),
        sa.Column("approved_amount", sa.Numeric(18, 4), nullable=True),
        sa.Column("paid_amount", sa.Numeric(18, 4), nullable=True),
        sa.Column("rejection_reason", sa.Text(), nullable=True),
        sa.Column("closed_at", sa.DateTime(timezone=True), nullable=True),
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
            ["insurance_policy_id"],
            ["insurance_policy.id"],
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["asset_id"],
            ["asset.id"],
            ondelete="SET NULL",
        ),
    )
    op.create_index(
        op.f("ix_insurance_claim_claim_number"),
        "insurance_claim",
        ["claim_number"],
        unique=True,
    )
    op.create_index(
        op.f("ix_insurance_claim_insurance_policy_id"),
        "insurance_claim",
        ["insurance_policy_id"],
        unique=False,
    )
    op.create_index(
        op.f("ix_insurance_claim_status"),
        "insurance_claim",
        ["status"],
        unique=False,
    )
    op.create_index(
        op.f("ix_insurance_claim_incident_date"),
        "insurance_claim",
        ["incident_date"],
        unique=False,
    )

    op.create_table(
        "insurance_claim_payout",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("insurance_claim_id", sa.String(), nullable=False),
        sa.Column("payout_date", sa.Date(), nullable=False),
        sa.Column("amount", sa.Numeric(18, 4), nullable=False),
        sa.Column("currency", sa.String(3), nullable=False),
        sa.Column("reference", sa.String(128), nullable=True),
        sa.Column("payment_method", sa.String(32), nullable=True),
        sa.Column("reconciled_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column("created_by", sa.String(255), nullable=True),
        sa.PrimaryKeyConstraint("id"),
        sa.ForeignKeyConstraint(
            ["insurance_claim_id"],
            ["insurance_claim.id"],
            ondelete="CASCADE",
        ),
    )
    op.create_index(
        op.f("ix_insurance_claim_payout_insurance_claim_id"),
        "insurance_claim_payout",
        ["insurance_claim_id"],
        unique=False,
    )
    op.create_index(
        op.f("ix_insurance_claim_payout_payout_date"),
        "insurance_claim_payout",
        ["payout_date"],
        unique=False,
    )


def downgrade() -> None:
    op.drop_index(
        op.f("ix_insurance_claim_payout_payout_date"),
        table_name="insurance_claim_payout",
    )
    op.drop_index(
        op.f("ix_insurance_claim_payout_insurance_claim_id"),
        table_name="insurance_claim_payout",
    )
    op.drop_table("insurance_claim_payout")
    op.drop_index(op.f("ix_insurance_claim_incident_date"), table_name="insurance_claim")
    op.drop_index(op.f("ix_insurance_claim_status"), table_name="insurance_claim")
    op.drop_index(
        op.f("ix_insurance_claim_insurance_policy_id"),
        table_name="insurance_claim",
    )
    op.drop_index(op.f("ix_insurance_claim_claim_number"), table_name="insurance_claim")
    op.drop_table("insurance_claim")
    op.drop_index(
        op.f("ix_insurance_endorsement_effective_date"),
        table_name="insurance_endorsement",
    )
    op.drop_index(
        op.f("ix_insurance_endorsement_insurance_policy_id"),
        table_name="insurance_endorsement",
    )
    op.drop_table("insurance_endorsement")
    op.drop_index(
        op.f("ix_insurance_policy_asset_insurance_policy_id"),
        table_name="insurance_policy_asset",
    )
    op.drop_table("insurance_policy_asset")
    op.drop_index(op.f("ix_insurance_policy_end_date"), table_name="insurance_policy")
    op.drop_index(op.f("ix_insurance_policy_start_date"), table_name="insurance_policy")
    op.drop_index(
        op.f("ix_insurance_policy_insurer_vendor_id"),
        table_name="insurance_policy",
    )
    op.drop_index(op.f("ix_insurance_policy_policy_number"), table_name="insurance_policy")
    op.drop_table("insurance_policy")
