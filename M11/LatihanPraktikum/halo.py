from fastapi import FastAPI

app = FastAPI(title="Latihan Praktikum - Halo")


@app.get("/halo/{nama}")
def sapa(nama: str):
    return {"pesan": f"Halo, {nama}! Selamat datang di API FastAPI."}
