"""tambah kolom deskripsi

Revision ID: 9c6529064684
Revises: 75aa58af5a8d
Create Date: 2026-12-09 22:11:16.422079

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '9c6529064684'
down_revision: Union[str, Sequence[str], None] = '75aa58af5a8d'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('matkul', sa.Column('deskripsi', sa.Text(), nullable=True))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('matkul', 'deskripsi')
