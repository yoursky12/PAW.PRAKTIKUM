from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import engine
from app.models import Matkul

with Session(engine) as db:
    stmt = select(Matkul).where(Matkul.sks == 3).order_by(Matkul.nama)
    daftar = db.scalars(stmt).all()

    print("Daftar Mata Kuliah ber-SKS 3 (urut nama):")
    for m in daftar:
        print(f"- {m.kode} | {m.nama} ({m.sks} SKS)")
