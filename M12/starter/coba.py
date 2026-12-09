from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import engine
from app.models import Matkul

# Sesi 1: db.add() TANPA db.commit()
with Session(engine) as db:
    baru = Matkul(kode="IF25-31002", nama="Kecerdasan Buatan", sks=3)
    db.add(baru)
    # db.commit() sengaja dihapus
    print(f"Menjalankan db.add({baru.kode}) TANPA db.commit()...")

# Sesi 2: Cek ulang isi database setelah sesi 1 ditutup
with Session(engine) as db:
    stmt = select(Matkul).where(Matkul.sks == 3).order_by(Matkul.nama)
    daftar = db.scalars(stmt).all()

    print("\nDaftar Mata Kuliah ber-SKS 3 di PostgreSQL (sesi baru):")
    for m in daftar:
        print(f"- {m.kode} | {m.nama} ({m.sks} SKS)")
