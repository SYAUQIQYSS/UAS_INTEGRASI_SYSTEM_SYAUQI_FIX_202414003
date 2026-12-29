from fastapi import FastAPI, HTTPException, Query, status
from pydantic import BaseModel, Field, EmailStr, model_validator
from typing import Optional, Literal
from datetime import date, datetime
import uuid

app = FastAPI(
    title="REST API Tata Kelola Penerimaan Zakat dan Infak",
    description="UAS Integrasi Sistem - Universitas Muhammadiyah Gombong",
    version="1.0.0"
)

# --- SCHEMA & VALIDASI ---
class DonaturCreate(BaseModel):
    nama: str = Field(..., min_length=2, examples=["Budi Santoso"])
    no_hp: str = Field(..., min_length=10, examples=["081234567890"])
    email: EmailStr = Field(..., examples=["budi@email.com"])
    alamat: str = Field(..., examples=["Jl. Yos Sudarso No. 12, Gombong"])

JenisDana = Literal["ZAKAT_FITRAH", "ZAKAT_MAAL", "INFAK_TERIKAT", "INFAK_TIDAK_TERIKAT"]
MetodePembayaran = Literal["TUNAI", "TRANSFER_BANK", "QRIS"]

class PenerimaanCreate(BaseModel):
    id_donatur: int = Field(..., gt=0)
    jenis_dana: JenisDana
    metode_pembayaran: MetodePembayaran
    no_rekening: Optional[str] = None
    nama_bank: Optional[str] = None
    nominal: float = Field(..., gt=0, description="Nominal harus lebih besar dari 0")
    tgl_transaksi: date
    keterangan: Optional[str] = ""

    @model_validator(mode="after")
    def cek_transfer_bank(self):
        if self.metode_pembayaran == "TRANSFER_BANK":
            if not self.no_rekening or not self.nama_bank:
                raise ValueError("no_rekening dan nama_bank wajib diisi untuk metode TRANSFER_BANK")
        return self

class PenerimaanUpdate(BaseModel):
    jenis_dana: Optional[JenisDana] = None
    metode_pembayaran: Optional[MetodePembayaran] = None
    no_rekening: Optional[str] = None
    nama_bank: Optional[str] = None
    nominal: Optional[float] = Field(None, gt=0)
    tgl_transaksi: Optional[date] = None
    keterangan: Optional[str] = None

# --- PENYIMPANAN SEMENTARA (IN-MEMORY) ---
db_donatur = []
db_penerimaan = []

# --- 1. KELOLA DATA MUZAKKI / DONATUR ---
@app.post("/api/donatur", status_code=status.HTTP_201_CREATED, tags=["Donatur"])
def tambah_donatur(payload: DonaturCreate):
    new_id = len(db_donatur) + 1
    data = {
        "id": new_id,
        **payload.model_dump(),
        "created_at": datetime.now().isoformat()
    }
    db_donatur.append(data)
    return {"status": "success", "message": "Donatur berhasil ditambahkan", "data": data}

@app.get("/api/donatur", tags=["Donatur"])
def list_donatur():
    return {"status": "success", "total": len(db_donatur), "data": db_donatur}

@app.get("/api/donatur/{donatur_id}", tags=["Donatur"])
def detail_donatur(donatur_id: int):
    donatur = next((d for d in db_donatur if d["id"] == donatur_id), None)
    if not donatur:
        raise HTTPException(status_code=404, detail=f"Donatur dengan ID {donatur_id} tidak ditemukan")
    
    riwayat = [p for p in db_penerimaan if p["id_donatur"] == donatur_id]
    return {
        "status": "success",
        "data": {**donatur, "riwayat_transaksi": riwayat}
    }

# --- 2. KELOLA PENERIMAAN ZAKAT & INFAK ---
@app.post("/api/penerimaan", status_code=status.HTTP_201_CREATED, tags=["Penerimaan"])
def tambah_penerimaan(payload: PenerimaanCreate):
    if not any(d["id"] == payload.id_donatur for d in db_donatur):
        raise HTTPException(status_code=404, detail=f"Donatur dengan ID {payload.id_donatur} tidak ditemukan")

    new_id = len(db_penerimaan) + 1
    ref_number = f"ZKT-{datetime.now().strftime('%Y%m%d')}-{uuid.uuid4().hex[:6].upper()}"
    
    data = {
        "id": new_id,
        "ref_number": ref_number,
        "status": "MENUNGGU_VERIFIKASI",
        **payload.model_dump(mode="json"),
        "created_at": datetime.now().isoformat()
    }
    db_penerimaan.append(data)
    return {"status": "success", "message": "Transaksi berhasil dicatat", "data": data}

@app.get("/api/penerimaan", tags=["Penerimaan"])
def list_penerimaan(
    jenis_dana: Optional[str] = Query(None, description="Filter berdasarkan jenis_dana"),
    tgl_mulai: Optional[date] = Query(None, description="Format YYYY-MM-DD"),
    tgl_selesai: Optional[date] = Query(None, description="Format YYYY-MM-DD")
):
    hasil = db_penerimaan
    if jenis_dana:
        hasil = [p for p in hasil if p["jenis_dana"] == jenis_dana]
    if tgl_mulai:
        hasil = [p for p in hasil if date.fromisoformat(p["tgl_transaksi"]) >= tgl_mulai]
    if tgl_selesai:
        hasil = [p for p in hasil if date.fromisoformat(p["tgl_transaksi"]) <= tgl_selesai]
    
    return {"status": "success", "total": len(hasil), "data": hasil}

@app.get("/api/penerimaan/{identifier}", tags=["Penerimaan"])
def detail_penerimaan(identifier: str):
    transaksi = next(
        (p for p in db_penerimaan if str(p["id"]) == identifier or p["ref_number"] == identifier),
        None
    )
    if not transaksi:
        raise HTTPException(status_code=404, detail=f"Transaksi '{identifier}' tidak ditemukan")
    return {"status": "success", "data": transaksi}

@app.put("/api/penerimaan/{transaksi_id}", tags=["Penerimaan"])
def update_penerimaan(transaksi_id: int, payload: PenerimaanUpdate):
    transaksi = next((p for p in db_penerimaan if p["id"] == transaksi_id), None)
    if not transaksi:
        raise HTTPException(status_code=404, detail=f"Transaksi ID {transaksi_id} tidak ditemukan")
    if transaksi["status"] == "DIBATALKAN":
        raise HTTPException(status_code=400, detail="Transaksi yang sudah dibatalkan tidak dapat diubah")

    update_data = payload.model_dump(exclude_unset=True, mode="json")
    transaksi.update(update_data)
    return {"status": "success", "message": "Transaksi berhasil diperbarui", "data": transaksi}

@app.delete("/api/penerimaan/{transaksi_id}", tags=["Penerimaan"])
def batalkan_penerimaan(transaksi_id: int):
    transaksi = next((p for p in db_penerimaan if p["id"] == transaksi_id), None)
    if not transaksi:
        raise HTTPException(status_code=404, detail=f"Transaksi ID {transaksi_id} tidak ditemukan")
    
    transaksi["status"] = "DIBATALKAN"
    return {"status": "success", "message": "Transaksi berhasil dibatalkan", "data": transaksi}

# --- 3. RINGKASAN & LAPORAN PENERIMAAN ---
@app.get("/api/laporan/ringkasan", tags=["Laporan"])
def laporan_ringkasan():
    aktif = [p for p in db_penerimaan if p["status"] != "DIBATALKAN"]
    ringkasan = {}
    total_keseluruhan = 0.0

    for p in aktif:
        jd = p["jenis_dana"]
        ringkasan[jd] = ringkasan.get(jd, 0.0) + p["nominal"]
        total_keseluruhan += p["nominal"]

    return {
        "status": "success",
        "data": {
            "per_jenis_dana": ringkasan,
            "total_keseluruhan": total_keseluruhan
        }
    }