-- Studi Kasus UTS: Jurnal Latihan Olahraga (NIM: 124140106)
-- Rancangan tabel kategori dan item dengan tipe kolom dan constraint

CREATE TABLE kategori (
    id SERIAL PRIMARY KEY,
    nama VARCHAR(50) UNIQUE NOT NULL,
    deskripsi TEXT
);

CREATE TABLE item (
    id SERIAL PRIMARY KEY,
    judul VARCHAR(120) NOT NULL CHECK (char_length(trim(judul)) >= 3),
    kategori_id INT NOT NULL REFERENCES kategori(id) ON DELETE RESTRICT,
    tanggal DATE NOT NULL,
    durasi INT NOT NULL CHECK (durasi > 0),
    kalori INT NOT NULL CHECK (kalori >= 0),
    dibuat_pada TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
