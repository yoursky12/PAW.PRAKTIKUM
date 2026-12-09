-- Data awal kategori & item dari Website UTS (Jurnal Latihan Olahraga)

INSERT INTO kategori (nama, deskripsi) VALUES
    ('Kardio', 'Latihan peningkatan daya tahan jantung dan paru-paru'),
    ('Permainan', 'Olahraga berbasis permainan dan tim'),
    ('Kelenturan', 'Latihan peregangan, keseimbangan, dan fleksibilitas tubuh'),
    ('Kekuatan', 'Latihan pembentukan dan ketahanan otot');

INSERT INTO item (judul, kategori_id, tanggal, durasi, kalori) VALUES
    ('Lari 3 KM', 1, '2026-10-29', 30, 200),
    ('Basket', 2, '2026-11-12', 120, 650),
    ('Jogging', 1, '2026-10-28', 60, 500),
    ('Yoga', 3, '2026-10-27', 90, 450),
    ('Push Up', 4, '2026-10-26', 1, 7),
    ('Pull Up', 4, '2026-10-25', 1, 11),
    ('Senam Irama', 1, '2026-10-24', 45, 500),
    ('Squats Jump', 4, '2026-10-23', 1, 100),
    ('Marathon', 1, '2026-10-22', 120, 2500),
    ('Jumping Jack', 4, '2026-10-22', 1, 16),
    ('Berenang', 1, '2026-10-20', 30, 550);
