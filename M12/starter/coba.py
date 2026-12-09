from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.database import engine
from app.models import Matkul

with Session(engine) as db:
    baru = Matkul(kode="IF25-31001", nama="Sistem Operasi", sks=3)
    db.add(baru)
    try:
        db.commit()
        print(f"Berhasil menambahkan: {baru.kode} | {baru.nama} ({baru.sks} SKS)")
    except IntegrityError:
        db.rollback()
        print(f"Kode {baru.kode} sudah ada di PostgreSQL (data tetap tersimpan dari eksekusi sebelumnya).")

    stmt = select(Matkul).where(Matkul.sks == 3).order_by(Matkul.nama)
    daftar = db.scalars(stmt).all()

    print("\nDaftar Mata Kuliah ber-SKS 3 (urut nama):")
    for m in daftar:
        print(f"- {m.kode} | {m.nama} ({m.sks} SKS)")
