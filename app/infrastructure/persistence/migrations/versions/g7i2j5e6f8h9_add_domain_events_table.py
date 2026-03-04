"""add_domain_events_table

Revision ID: g7i2j5e6f8h9
Revises: f6h1i4d5e7g8
Create Date: 2026-03-04

"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = "g7i2j5e6f8h9"
down_revision: Union[str, Sequence[str], None] = "f6h1i4d5e7g8"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "domain_events",
        sa.Column("id", sa.String(), nullable=False),
        sa.Column("entity_type", sa.String(), nullable=False),
        sa.Column("entity_id", sa.String(), nullable=False),
        sa.Column("action", sa.String(), nullable=False),
        sa.Column("occurred_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("payload", sa.JSON(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(op.f("ix_domain_events_entity_type"), "domain_events", ["entity_type"], unique=False)
    op.create_index(op.f("ix_domain_events_entity_id"), "domain_events", ["entity_id"], unique=False)
    op.create_index(op.f("ix_domain_events_occurred_at"), "domain_events", ["occurred_at"], unique=False)


def downgrade() -> None:
    op.drop_index(op.f("ix_domain_events_occurred_at"), table_name="domain_events")
    op.drop_index(op.f("ix_domain_events_entity_id"), table_name="domain_events")
    op.drop_index(op.f("ix_domain_events_entity_type"), table_name="domain_events")
    op.drop_table("domain_events")
