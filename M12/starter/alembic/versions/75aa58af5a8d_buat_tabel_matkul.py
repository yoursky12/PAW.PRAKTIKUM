"""buat tabel matkul

Revision ID: 75aa58af5a8d
Revises: 
Create Date: 2026-12-09 22:07:57.418800

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '75aa58af5a8d'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        'matkul',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('kode', sa.String(length=12), nullable=False),
        sa.Column('nama', sa.Text(), nullable=False),
        sa.Column('sks', sa.Integer(), nullable=False),
        sa.CheckConstraint('sks BETWEEN 1 AND 6', name='matkul_sks_check'),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('kode'),
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table('matkul')
