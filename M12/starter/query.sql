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
