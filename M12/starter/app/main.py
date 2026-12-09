from datetime import date, datetime

from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, selectinload

from app.database import get_db
from app.models import Item, Kategori, Matkul

app = FastAPI(title="API KRS & Jurnal Olahraga dengan PostgreSQL")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============================================================
# Schemas & Endpoints: Matkul (Bagian 3)
# ============================================================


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
    return {"pesan": "API KRS & Jurnal Olahraga dengan PostgreSQL berjalan"}


@app.get("/matkul", response_model=list[MatkulOut], tags=["Matkul"])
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


@app.get("/matkul/{kode}", response_model=MatkulOut, tags=["Matkul"])
def detail_matkul(kode: str, db: Session = Depends(get_db)):
    matkul = db.scalar(select(Matkul).where(Matkul.kode == kode))
    if not matkul:
        raise HTTPException(
            status_code=404,
            detail=f"Mata kuliah dengan kode '{kode}' tidak ditemukan",
        )
    return matkul


@app.post("/matkul", status_code=201, response_model=MatkulOut, tags=["Matkul"])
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


@app.put("/matkul/{kode}", response_model=MatkulOut, tags=["Matkul"])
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


@app.delete("/matkul/{kode}", status_code=204, tags=["Matkul"])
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


# ============================================================
# Schemas & Endpoints: Kategori & Item UTS (Bagian 4)
# Tema: Jurnal Latihan Olahraga
# ============================================================


class KategoriOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nama: str
    deskripsi: str | None = None


class ItemIn(BaseModel):
    judul: str = Field(min_length=3, max_length=120)
    kategori_id: int | None = None
    kategori: str | None = None
    tanggal: date
    durasi: int = Field(gt=0)
    kalori: int = Field(ge=0)


class ItemOut(BaseModel):
    id: int
    judul: str
    kategori_id: int
    kategori: str
    tanggal: date
    durasi: int
    kalori: int
    dibuat_pada: datetime


def _format_item(item: Item) -> ItemOut:
    return ItemOut(
        id=item.id,
        judul=item.judul,
        kategori_id=item.kategori_id,
        kategori=item.kategori_rel.nama,
        tanggal=item.tanggal,
        durasi=item.durasi,
        kalori=item.kalori,
        dibuat_pada=item.dibuat_pada,
    )


def _resolve_kategori(payload: ItemIn, db: Session) -> Kategori:
    kat = None
    if payload.kategori_id is not None:
        kat = db.get(Kategori, payload.kategori_id)
    elif payload.kategori:
        kat = db.scalar(select(Kategori).where(Kategori.nama == payload.kategori.strip()))
    if not kat:
        raise HTTPException(
            status_code=404,
            detail="Kategori tidak ditemukan. Isi 'kategori_id' atau 'kategori' yang valid.",
        )
    return kat


@app.get("/kategori", response_model=list[KategoriOut], tags=["UTS Jurnal Olahraga"])
def daftar_kategori(db: Session = Depends(get_db)):
    return db.scalars(select(Kategori).order_by(Kategori.id)).all()


@app.get("/item", response_model=list[ItemOut], tags=["UTS Jurnal Olahraga"])
def daftar_item(kategori: str | None = None, db: Session = Depends(get_db)):
    stmt = select(Item).options(selectinload(Item.kategori_rel)).order_by(Item.id)
    if kategori:
        stmt = stmt.join(Item.kategori_rel).where(Kategori.nama == kategori)
    items = db.scalars(stmt).all()
    return [_format_item(i) for i in items]


@app.get("/item/{item_id}", response_model=ItemOut, tags=["UTS Jurnal Olahraga"])
def detail_item(item_id: int, db: Session = Depends(get_db)):
    stmt = select(Item).options(selectinload(Item.kategori_rel)).where(Item.id == item_id)
    item = db.scalar(stmt)
    if not item:
        raise HTTPException(status_code=404, detail=f"Item dengan id {item_id} tidak ditemukan")
    return _format_item(item)


@app.post("/item", status_code=201, response_model=ItemOut, tags=["UTS Jurnal Olahraga"])
def tambah_item(payload: ItemIn, db: Session = Depends(get_db)):
    kat = _resolve_kategori(payload, db)
    baru = Item(
        judul=payload.judul.strip(),
        kategori_id=kat.id,
        tanggal=payload.tanggal,
        durasi=payload.durasi,
        kalori=payload.kalori,
    )
    db.add(baru)
    db.commit()
    db.refresh(baru)
    baru.kategori_rel = kat
    return _format_item(baru)


@app.put("/item/{item_id}", response_model=ItemOut, tags=["UTS Jurnal Olahraga"])
def ubah_item(item_id: int, payload: ItemIn, db: Session = Depends(get_db)):
    stmt = select(Item).options(selectinload(Item.kategori_rel)).where(Item.id == item_id)
    item = db.scalar(stmt)
    if not item:
        raise HTTPException(status_code=404, detail=f"Item dengan id {item_id} tidak ditemukan")
    kat = _resolve_kategori(payload, db)
    item.judul = payload.judul.strip()
    item.kategori_id = kat.id
    item.tanggal = payload.tanggal
    item.durasi = payload.durasi
    item.kalori = payload.kalori
    db.commit()
    db.refresh(item)
    item.kategori_rel = kat
    return _format_item(item)


@app.delete("/item/{item_id}", status_code=204, tags=["UTS Jurnal Olahraga"])
def hapus_item(item_id: int, db: Session = Depends(get_db)):
    item = db.get(Item, item_id)
    if not item:
        raise HTTPException(status_code=404, detail=f"Item dengan id {item_id} tidak ditemukan")
    db.delete(item)
    db.commit()
    return None
