-- Pertemuan 12: Basis Data PostgreSQL (Database: krs_124140106)
-- ============================================================
-- Nomor 1: Cek tabel dan data awal hasil schema.sql & seed.sql
-- Perintah terminal:
--   createdb -U postgres krs_124140106
--   psql -U postgres -d krs_124140106 -f schema.sql
--   psql -U postgres -d krs_124140106 -f seed.sql
-- ============================================================

SELECT * FROM mahasiswa;
SELECT * FROM matkul;
SELECT * FROM krs;

-- ============================================================
-- Nomor 2: Tambahkan data diri ke mahasiswa dan 3 mata kuliah ke krs
-- ============================================================

INSERT INTO mahasiswa (nim, nama)
VALUES ('124140106', 'Frichintia Niken Gita Natasyah')
ON CONFLICT (nim) DO NOTHING;

INSERT INTO krs (mahasiswa_id, matkul_id, semester)
VALUES
  ((SELECT id FROM mahasiswa WHERE nim = '124140106'), 1, 3),
  ((SELECT id FROM mahasiswa WHERE nim = '124140106'), 2, 3),
  ((SELECT id FROM mahasiswa WHERE nim = '124140106'), 4, 3)
ON CONFLICT (mahasiswa_id, matkul_id, semester) DO NOTHING;

SELECT * FROM mahasiswa WHERE nim = '124140106';
SELECT * FROM krs WHERE mahasiswa_id = (SELECT id FROM mahasiswa WHERE nim = '124140106');
