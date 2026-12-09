# Tugas 4 Pengembangan Aplikasi Web — Integrasi Fitur AI pada Website UTS

| Keterangan | Isi |
|---|---|
| **Nama** | Frichintia Niken Gita Natasyah |
| **NIM** | 124140106 |
| **Kelas** | RB |
| **Tema Website UTS** | Jurnal Latihan Olahraga |
| **Fitur AI** | Prediksi / Saran Kategori Latihan Otomatis (`Kardio`, `Permainan`, `Kelenturan`, `Kekuatan`) |
| **Tautan Repository** | https://github.com/yoursky12/PAW.PRAKTIKUM |

---

## 1. Alasan Memilih Alat (Tiga Pertanyaan Evaluasi)

1. **Apakah masalahnya memang butuh AI/LLM dan alat yang dipilih sesuai skalanya?**
   Ya. Penamaan latihan olahraga oleh pengguna sangat beragam (misal *"Lari sore 5K"*, *"Pull up 3 set"*, *"Yoga pemulihan"*), sehingga klasifikasi berbasis LLM lewat endpoint REST sederhana (`POST /ai/saran-kategori`) jauh lebih fleksibel daripada aturan `if-else` manual, tanpa perlu melatih model deep learning sendiri dari nol.
2. **Apakah alat mudah diintegrasikan dengan arsitektur yang sudah ada (React + FastAPI + PostgreSQL)?**
   Ya. FastAPI + `httpx` + Pydantic dapat memanggil API OpenAI-compatible (Ollama lokal maupun penyedia cloud) dengan format JSON tervalidasi (`SaranKategoriOut`), sementara frontend React cukup memanggil `fetch()` dengan `AbortController`.
3. **Apakah biaya, privasi, dan keamanan terkendali?**
   Ya. Seluruh panggilan AI dilakukan dari sisi backend FastAPI dengan kunci API hanya di berkas `.env` (diabaikan `.gitignore`), mendukung mode `tiruan` dan Ollama lokal tanpa biaya, serta memvalidasi keluaran agar tidak pernah meneruskan teks bebas (`502` bila invalid).

---

## 2. Endpoint FastAPI (`POST /ai/saran-kategori`)

Diimplementasikan pada `M12/starter/app/main.py`:
- **Input (`SaranKategoriIn`):** `judul` (3–120 karakter), `durasi` (opsional, `> 0`), `kalori` (opsional, `>= 0`).
- **Output (`SaranKategoriOut`):** `kategori` (`Literal["Kardio", "Permainan", "Kelenturan", "Kekuatan"]`), `keyakinan` (`0.0–1.0`), `alasan`.
- **Keamanan:** `LLM_MODE`, `LLM_BASE_URL`, `LLM_MODEL`, `LLM_API_KEY` dibaca dari `.env`; keluaran LLM divalidasi dengan `SaranKategoriOut.model_validate_json()` dan mengembalikan `502` bila gagal.

### Tangkapan Layar `/docs` (`POST /ai/saran-kategori`)
*(Tempel tangkapan layar hasil uji `POST /ai/saran-kategori` di `http://127.0.0.1:8000/docs`.)*

---

## 3. Integrasi Antarmuka React (`T:\uts-paw\app\src\pages\Tambah.jsx`)

- **Keadaan memuat:** tombol `Saran Kategori AI` nonaktif saat memproses + teks status perkiraan waktu 1–3 detik.
- **Tombol Batal:** memakai `AbortController` untuk membatalkan permintaan yang sedang berjalan.
- **Label AI:** kotak saran menampilkan badge **`Dibuat AI`** beserta skor keyakinan (`%`) dan alasan.
- **Hasil dapat diedit:** dropdown `Kategori` tetap terbuka agar pengguna bisa mengubah saran AI (terutama bila keyakinan `< 60%`) sebelum menyimpan ke PostgreSQL.

### Tangkapan Layar Website UTS (Memuat, Batal, Label `Dibuat AI`, Edit & Simpan)
*(Tempel tangkapan layar halaman `http://localhost:5173/tambah` saat meminta saran AI, hasil berlabel `Dibuat AI`, dan setelah disimpan ke daftar Koleksi.)*
