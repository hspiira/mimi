"""phase4a_purchase_request_line_approval

Revision ID: n4q9r2l5o7
Revises: m3p8q1k4n6
Create Date: 2026

"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = "n4q9r2l5o7"
down_revision: Union[str, Sequence[str], None] = "m3p8q1k4n6"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "purchase_request_line",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("purchase_request_id", sa.String(), nullable=False),
        sa.Column("line_number", sa.SmallInteger(), nullable=False),
        sa.Column("description", sa.String(500), nullable=False),
        sa.Column("quantity", sa.Numeric(12, 4), nullable=False),
        sa.Column("unit_of_measure", sa.String(32), nullable=True),
        sa.Column("estimated_unit_price", sa.Numeric(18, 4), nullable=True),
        sa.Column("estimated_total_amount", sa.Numeric(18, 4), nullable=True),
        sa.Column("currency", sa.String(3), nullable=True),
        sa.Column("asset_category_id", sa.String(), nullable=True),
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
        sa.ForeignKeyConstraint(
            ["purchase_request_id"],
            ["purchase_request.id"],
            ondelete="CASCADE",
        ),
        sa.ForeignKeyConstraint(
            ["asset_category_id"],
            ["asset_category.id"],
            ondelete="SET NULL",
        ),
    )
    op.create_index(
        op.f("ix_purchase_request_line_purchase_request_id"),
        "purchase_request_line",
        ["purchase_request_id"],
        unique=False,
    )

    op.create_table(
        "approval",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("approvable_type", sa.String(64), nullable=False),
        sa.Column("approvable_id", sa.String(), nullable=False),
        sa.Column("approval_level", sa.SmallInteger(), nullable=False),
        sa.Column("status", sa.String(32), nullable=False),
        sa.Column("approver_user_id", sa.String(), nullable=True),
        sa.Column("due_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("decided_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("decision_notes", sa.Text(), nullable=True),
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
            ["approver_user_id"],
            ["users.id"],
            ondelete="SET NULL",
        ),
    )
    op.create_index(
        op.f("ix_approval_approvable_id"),
        "approval",
        ["approvable_id"],
        unique=False,
    )
    op.create_index(
        op.f("ix_approval_status"),
        "approval",
        ["status"],
        unique=False,
    )


def downgrade() -> None:
    op.drop_index(
        op.f("ix_approval_status"),
        table_name="approval",
    )
    op.drop_index(
        op.f("ix_approval_approvable_id"),
        table_name="approval",
    )
    op.drop_table("approval")
    op.drop_index(
        op.f("ix_purchase_request_line_purchase_request_id"),
        table_name="purchase_request_line",
    )
    op.drop_table("purchase_request_line")
