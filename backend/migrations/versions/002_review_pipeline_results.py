"""Persist integrated review findings, verification, and metrics."""

from alembic import op
import sqlalchemy as sa


revision = "002_review_pipeline_results"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "finding_verifications",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("finding_id", sa.Integer(), sa.ForeignKey("findings.id"), nullable=False),
        sa.Column("verified", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column("confidence", sa.Float(), nullable=False),
        sa.Column("reason", sa.Text(), nullable=False),
        sa.Column("created_at", sa.DateTime(), nullable=False),
    )
    op.create_index("ix_finding_verifications_finding_id", "finding_verifications", ["finding_id"])
    op.create_table(
        "review_metrics",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("review_id", sa.Integer(), sa.ForeignKey("reviews.id"), nullable=False),
        sa.Column("correlation_id", sa.String(length=64), nullable=False),
        sa.Column("latency_ms", sa.Float(), nullable=False),
        sa.Column("input_tokens", sa.Integer(), nullable=False),
        sa.Column("output_tokens", sa.Integer(), nullable=False),
        sa.Column("estimated_cost_usd", sa.Float(), nullable=False),
        sa.Column("finding_count", sa.Integer(), nullable=False),
        sa.Column("failure", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column("created_at", sa.DateTime(), nullable=False),
    )
    op.create_index("ix_review_metrics_review_id", "review_metrics", ["review_id"])
    op.create_index("ix_review_metrics_correlation_id", "review_metrics", ["correlation_id"], unique=True)


def downgrade() -> None:
    op.drop_index("ix_review_metrics_correlation_id", table_name="review_metrics")
    op.drop_index("ix_review_metrics_review_id", table_name="review_metrics")
    op.drop_table("review_metrics")
    op.drop_index("ix_finding_verifications_finding_id", table_name="finding_verifications")
    op.drop_table("finding_verifications")
