from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Matkul

app = FastAPI(title="API KRS dengan PostgreSQL")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class MatkulIn(BaseModel):
    kode: str = Field(pattern=r"^IF\d{2}-\d{5}$")
    nama: str = Field(min_length=3)
    sks: int = Field(ge=1, le=6)
    deskripsi: str | None = None


class MatkulOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    kode: str
    nama: str
    sks: int
    deskripsi: str | None = None


@app.get("/")
def beranda():
    return {"pesan": "API KRS dengan PostgreSQL berjalan"}


@app.get("/matkul", response_model=list[MatkulOut])
def daftar_matkul(
    sks: int | None = None,
    batas: int = 11,
    db: Session = Depends(get_db),
):
    stmt = select(Matkul).order_by(Matkul.id)
    if sks is not None:
        stmt = stmt.where(Matkul.sks == sks)
    stmt = stmt.limit(batas)
    return db.scalars(stmt).all()


@app.get("/matkul/{kode}", response_model=MatkulOut)
def detail_matkul(kode: str, db: Session = Depends(get_db)):
    matkul = db.scalar(select(Matkul).where(Matkul.kode == kode))
    if not matkul:
        raise HTTPException(
            status_code=404,
            detail=f"Mata kuliah dengan kode '{kode}' tidak ditemukan",
        )
    return matkul


@app.post("/matkul", status_code=201, response_model=MatkulOut)
def tambah_matkul(item: MatkulIn, db: Session = Depends(get_db)):
    baru = Matkul(**item.model_dump())
    db.add(baru)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail=f"Mata kuliah dengan kode '{item.kode}' sudah ada",
        )
    db.refresh(baru)
    return baru


@app.put("/matkul/{kode}", response_model=MatkulOut)
def ubah_matkul(kode: str, item: MatkulIn, db: Session = Depends(get_db)):
    matkul = db.scalar(select(Matkul).where(Matkul.kode == kode))
    if not matkul:
        raise HTTPException(
            status_code=404,
            detail=f"Mata kuliah dengan kode '{kode}' tidak ditemukan",
        )
    matkul.kode = item.kode
    matkul.nama = item.nama
    matkul.sks = item.sks
    matkul.deskripsi = item.deskripsi
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail=f"Mata kuliah dengan kode '{item.kode}' sudah ada",
        )
    db.refresh(matkul)
    return matkul


@app.delete("/matkul/{kode}", status_code=204)
def hapus_matkul(kode: str, db: Session = Depends(get_db)):
    matkul = db.scalar(select(Matkul).where(Matkul.kode == kode))
    if not matkul:
        raise HTTPException(
            status_code=404,
            detail=f"Mata kuliah dengan kode '{kode}' tidak ditemukan",
        )
    db.delete(matkul)
    db.commit()
    return None
