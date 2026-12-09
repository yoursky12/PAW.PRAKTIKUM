from datetime import date, datetime

from sqlalchemy import (
    CheckConstraint,
    Date,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Matkul(Base):
    __tablename__ = "matkul"
    __table_args__ = (
        CheckConstraint("sks BETWEEN 1 AND 6", name="matkul_sks_check"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    kode: Mapped[str] = mapped_column(String(12), unique=True, nullable=False)
    nama: Mapped[str] = mapped_column(Text, nullable=False)
    sks: Mapped[int] = mapped_column(Integer, nullable=False)
    deskripsi: Mapped[str | None] = mapped_column(Text, nullable=True)


class Kategori(Base):
    __tablename__ = "kategori"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nama: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    deskripsi: Mapped[str | None] = mapped_column(Text, nullable=True)

    items: Mapped[list["Item"]] = relationship(back_populates="kategori_rel")


class Item(Base):
    __tablename__ = "item"
    __table_args__ = (
        CheckConstraint("char_length(trim(judul)) >= 3", name="item_judul_min_len"),
        CheckConstraint("durasi > 0", name="item_durasi_pos"),
        CheckConstraint("kalori >= 0", name="item_kalori_nonneg"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    judul: Mapped[str] = mapped_column(String(120), nullable=False)
    kategori_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("kategori.id", ondelete="RESTRICT"),
        nullable=False,
    )
    tanggal: Mapped[date] = mapped_column(Date, nullable=False)
    durasi: Mapped[int] = mapped_column(Integer, nullable=False)
    kalori: Mapped[int] = mapped_column(Integer, nullable=False)
    dibuat_pada: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    kategori_rel: Mapped["Kategori"] = relationship(back_populates="items")
