"""buat tabel kategori dan item

Revision ID: f24c55d67e20
Revises: 9c6529064684
Create Date: 2026-12-09 22:44:43.763035

"""
from datetime import date
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f24c55d67e20'
down_revision: Union[str, Sequence[str], None] = '9c6529064684'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    kategori_table = op.create_table(
        'kategori',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('nama', sa.String(length=50), nullable=False),
        sa.Column('deskripsi', sa.Text(), nullable=True),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('nama'),
    )
    item_table = op.create_table(
        'item',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('judul', sa.String(length=120), nullable=False),
        sa.Column('kategori_id', sa.Integer(), nullable=False),
        sa.Column('tanggal', sa.Date(), nullable=False),
        sa.Column('durasi', sa.Integer(), nullable=False),
        sa.Column('kalori', sa.Integer(), nullable=False),
        sa.Column(
            'dibuat_pada',
            sa.DateTime(timezone=True),
            server_default=sa.text('now()'),
            nullable=False,
        ),
        sa.CheckConstraint('char_length(trim(judul)) >= 3', name='item_judul_min_len'),
        sa.CheckConstraint('durasi > 0', name='item_durasi_pos'),
        sa.CheckConstraint('kalori >= 0', name='item_kalori_nonneg'),
        sa.ForeignKeyConstraint(['kategori_id'], ['kategori.id'], ondelete='RESTRICT'),
        sa.PrimaryKeyConstraint('id'),
    )

    op.bulk_insert(
        kategori_table,
        [
            {'nama': 'Kardio', 'deskripsi': 'Latihan peningkatan daya tahan jantung dan paru-paru'},
            {'nama': 'Permainan', 'deskripsi': 'Olahraga berbasis permainan dan tim'},
            {'nama': 'Kelenturan', 'deskripsi': 'Latihan peregangan, keseimbangan, dan fleksibilitas tubuh'},
            {'nama': 'Kekuatan', 'deskripsi': 'Latihan pembentukan dan ketahanan otot'},
        ],
    )

    op.bulk_insert(
        item_table,
        [
            {'judul': 'Lari 3 KM', 'kategori_id': 1, 'tanggal': date(2026, 10, 29), 'durasi': 30, 'kalori': 200},
            {'judul': 'Basket', 'kategori_id': 2, 'tanggal': date(2026, 11, 12), 'durasi': 120, 'kalori': 650},
            {'judul': 'Jogging', 'kategori_id': 1, 'tanggal': date(2026, 10, 28), 'durasi': 60, 'kalori': 500},
            {'judul': 'Yoga', 'kategori_id': 3, 'tanggal': date(2026, 10, 27), 'durasi': 90, 'kalori': 450},
            {'judul': 'Push Up', 'kategori_id': 4, 'tanggal': date(2026, 10, 26), 'durasi': 1, 'kalori': 7},
            {'judul': 'Pull Up', 'kategori_id': 4, 'tanggal': date(2026, 10, 25), 'durasi': 1, 'kalori': 11},
            {'judul': 'Senam Irama', 'kategori_id': 1, 'tanggal': date(2026, 10, 24), 'durasi': 45, 'kalori': 500},
            {'judul': 'Squats Jump', 'kategori_id': 4, 'tanggal': date(2026, 10, 23), 'durasi': 1, 'kalori': 100},
            {'judul': 'Marathon', 'kategori_id': 1, 'tanggal': date(2026, 10, 22), 'durasi': 120, 'kalori': 2500},
            {'judul': 'Jumping Jack', 'kategori_id': 4, 'tanggal': date(2026, 10, 22), 'durasi': 1, 'kalori': 16},
            {'judul': 'Berenang', 'kategori_id': 1, 'tanggal': date(2026, 10, 20), 'durasi': 30, 'kalori': 550},
        ],
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table('item')
    op.drop_table('kategori')
