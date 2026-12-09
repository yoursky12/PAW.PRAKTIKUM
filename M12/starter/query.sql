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

-- ============================================================
-- Nomor 3: Query KRS lengkap semester 3 dengan JOIN tiga tabel
-- ============================================================

SELECT m.nim, m.nama AS mahasiswa, k.kode, k.nama AS matkul, k.sks, krs.semester
FROM krs
JOIN mahasiswa m ON m.id = krs.mahasiswa_id
JOIN matkul k ON k.id = krs.matkul_id
WHERE krs.semester = 3
ORDER BY m.nama, k.kode;

-- ============================================================
-- Nomor 4: Total SKS per mahasiswa di atas 6 (GROUP BY & HAVING)
-- ============================================================

SELECT m.nim, m.nama, SUM(k.sks) AS total_sks
FROM krs
JOIN mahasiswa m ON m.id = krs.mahasiswa_id
JOIN matkul k ON k.id = krs.matkul_id
GROUP BY m.id, m.nim, m.nama
HAVING SUM(k.sks) > 6
ORDER BY total_sks DESC, m.nama;
