"use client";

import { useRef, useState } from "react";

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://127.0.0.1:8000";
const KATEGORI_OPSI = ["akademik", "beasiswa", "jadwal", "lainnya"];

export default function Ringkas() {
  const [teks, setTeks] = useState("");
  const [memuat, setMemuat] = useState(false);
  const [galat, setGalat] = useState("");
  const [dibatalkan, setDibatalkan] = useState(false);
  const [hasil, setHasil] = useState(null);
  const controllerRef = useRef(null);

  async function kirimRingkas(e) {
    e.preventDefault();
    setGalat("");
    setDibatalkan(false);
    setMemuat(true);

    const controller = new AbortController();
    controllerRef.current = controller;

    try {
      const res = await fetch(`${API_URL}/ringkas`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ teks }),
        signal: controller.signal,
      });

      if (res.status === 502) {
        setGalat("Layanan AI bermasalah atau membalas format tidak valid (502). Silakan coba lagi.");
        return;
      }

      const data = await res.json();
      if (!res.ok) {
        const pesan = Array.isArray(data.detail)
          ? data.detail[0]?.msg || `Validasi gagal (${res.status}).`
          : data.detail || `Permintaan gagal (${res.status}).`;
        setGalat(pesan);
        return;
      }

      setHasil({
        kategori: data.kategori,
        poin: [...data.poin],
      });
    } catch (err) {
      if (err.name === "AbortError") {
        setDibatalkan(true);
      } else {
        setGalat("Gagal terhubung ke server FastAPI. Pastikan server berjalan lalu coba lagi.");
      }
    } finally {
      setMemuat(false);
      controllerRef.current = null;
    }
  }

  function batalkan() {
    controllerRef.current?.abort();
  }

  function ubahPoin(idx, nilaiBaru) {
    setHasil((prev) => {
      if (!prev) return prev;
      const salinan = [...prev.poin];
      salinan[idx] = nilaiBaru;
      return { ...prev, poin: salinan };
    });
  }

  return (
    <main style={{ maxWidth: 720, margin: "2rem auto", padding: "0 1rem", fontFamily: "system-ui, sans-serif" }}>
      <h1>Ringkas Pengumuman</h1>

      <form onSubmit={kirimRingkas} style={{ display: "grid", gap: "0.75rem" }}>
        <label htmlFor="teks">Teks Pengumuman (50 – 4600 karakter)</label>
        <textarea
          id="teks"
          rows={6}
          value={teks}
          onChange={(e) => setTeks(e.target.value)}
          placeholder="Tempel teks pengumuman kampus di sini (minimal 50 karakter)..."
          disabled={memuat}
          style={{ width: "100%", padding: "0.75rem", borderRadius: 8, border: "1px solid #cbd5e1" }}
        />
        <small style={{ color: "#475569" }}>Panjang teks: {teks.length} karakter</small>

        <div style={{ display: "flex", gap: "0.75rem", alignItems: "center" }}>
          <button
            type="submit"
            disabled={memuat}
            style={{
              padding: "0.6rem 1.2rem",
              borderRadius: 8,
              border: "none",
              background: memuat ? "#94a3b8" : "#2563eb",
              color: "#ffffff",
              fontWeight: 600,
              cursor: memuat ? "not-allowed" : "pointer",
            }}
          >
            {memuat ? "Meringkas..." : "Ringkas"}
          </button>

          {memuat && (
            <button
              type="button"
              onClick={batalkan}
              style={{
                padding: "0.6rem 1.2rem",
                borderRadius: 8,
                border: "1px solid #dc2626",
                background: "#ffffff",
                color: "#dc2626",
                fontWeight: 600,
                cursor: "pointer",
              }}
            >
              Batalkan
            </button>
          )}
        </div>
      </form>

      {memuat && (
        <p role="status" style={{ marginTop: "1rem", color: "#1d4ed8" }}>
          Sedang memproses ringkasan... Perkiraan waktu 2–5 detik.
        </p>
      )}

      {dibatalkan && (
        <p role="status" style={{ marginTop: "1rem", color: "#b45309" }}>
          Permintaan ringkasan dibatalkan oleh pengguna.
        </p>
      )}

      {galat && (
        <p
          role="alert"
          style={{
            marginTop: "1rem",
            padding: "0.75rem 1rem",
            borderRadius: 8,
            background: "#fee2e2",
            color: "#991b1b",
          }}
        >
          {galat}
        </p>
      )}

      {hasil && (
        <section
          style={{
            marginTop: "1.5rem",
            padding: "1.25rem",
            borderRadius: 10,
            border: "1px solid #cbd5e1",
            background: "#f8fafc",
          }}
        >
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: "0.75rem" }}>
            <h2 style={{ margin: 0, fontSize: "1.1rem" }}>Hasil Ringkasan (Dapat Diedit)</h2>
            <span
              style={{
                background: "#dbeafe",
                color: "#1e40af",
                padding: "0.2rem 0.65rem",
                borderRadius: 999,
                fontSize: "0.8rem",
                fontWeight: 700,
              }}
            >
              Dibuat AI
            </span>
          </div>

          <label htmlFor="kategori-hasil" style={{ display: "block", fontWeight: 600, marginBottom: "0.35rem" }}>
            Kategori
          </label>
          <select
            id="kategori-hasil"
            value={hasil.kategori}
            onChange={(e) => setHasil({ ...hasil, kategori: e.target.value })}
            style={{ padding: "0.45rem 0.65rem", borderRadius: 6, border: "1px solid #cbd5e1", marginBottom: "1rem" }}
          >
            {KATEGORI_OPSI.map((kat) => (
              <option key={kat} value={kat}>
                {kat}
              </option>
            ))}
          </select>

          <div style={{ display: "grid", gap: "0.6rem" }}>
            {hasil.poin.map((p, idx) => (
              <div key={idx}>
                <label htmlFor={`poin-${idx}`} style={{ display: "block", fontSize: "0.85rem", fontWeight: 600 }}>
                  Poin {idx + 1}
                </label>
                <input
                  id={`poin-${idx}`}
                  type="text"
                  value={p}
                  onChange={(e) => ubahPoin(idx, e.target.value)}
                  style={{ width: "100%", padding: "0.5rem 0.65rem", borderRadius: 6, border: "1px solid #cbd5e1" }}
                />
              </div>
            ))}
          </div>
        </section>
      )}
    </main>
  );
}
