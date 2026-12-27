"""Add events.generates_qr_ticket to databases whose events table was created without it.

Revision ID: 20261227_events_qr_flag
Revises: 20261111_unify_bots
"""
from alembic import op

revision = "20261227_events_qr_flag"
down_revision = "20261111_unify_bots"
branch_labels = None
depends_on = None


def upgrade():
    # IF NOT EXISTS: на порожній базі колонку вже створює 20261111_unify_bots.
    op.execute("ALTER TABLE events ADD COLUMN IF NOT EXISTS generates_qr_ticket BOOLEAN NOT NULL DEFAULT false")


def downgrade():
    # Колонку не видаляємо: вона є в описі таблиці з 20261111_unify_bots, а видалення стерло б дані.
    pass
