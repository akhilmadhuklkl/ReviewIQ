"""Add cost analytics dimensions to review metrics."""
from alembic import op
import sqlalchemy as sa

revision = "004_cost_dimensions"
down_revision = "003_team_persistence"
branch_labels = None
depends_on = None

def upgrade() -> None:
    for name in ("repository", "organization"):
        op.add_column("review_metrics", sa.Column(name, sa.String(length=255), nullable=True))
        op.create_index(f"ix_review_metrics_{name}", "review_metrics", [name])
    op.add_column("review_metrics", sa.Column("model", sa.String(length=128), nullable=True))
    op.create_index("ix_review_metrics_model", "review_metrics", ["model"])

def downgrade() -> None:
    op.drop_index("ix_review_metrics_model", table_name="review_metrics")
    op.drop_column("review_metrics", "model")
    for name in ("organization", "repository"):
        op.drop_index(f"ix_review_metrics_{name}", table_name="review_metrics")
        op.drop_column("review_metrics", name)
