# REST API Tata Kelola Penerimaan Zakat dan Infak

Proyek Ujian Akhir Semester (UAS) Mata Kuliah **Integrasi Sistem (System Integration)**  
Program Studi Teknologi Informasi — Universitas Muhammadiyah Gombong  
Dosen Pengampu: Ardian Webi Kirda, S.Kom., M.Eng

## Arsitektur Sistem
Proyek ini menggunakan pendekatan terpisah antara layanan basis data (*data services*) dan layanan API (*api services*):
- **data-services/db-donatur-mscv**: Layanan database relasional (Docker MariaDB) untuk data muzakki/donatur.
- **data-services/db-penerimaan-mscv**: Layanan database relasional (Docker MariaDB) untuk data transaksi penerimaan zakat & infak.
- **api-services/zakat_api_services**: Layanan RESTful API berbasis Python **FastAPI** dengan validasi Pydantic dan dokumentasi otomatis Swagger/OpenAPI.

## Daftar Endpoint

| Method | Endpoint | Keterangan |
| :--- | :--- | :--- |
| `POST` | `/api/donatur` | Menambahkan data donatur/muzakki baru |
| `GET` | `/api/donatur` | Menampilkan seluruh data donatur |
| `GET` | `/api/donatur/{id}` | Detail satu donatur beserta riwayat transaksinya |
| `POST` | `/api/penerimaan` | Mencatat transaksi penerimaan baru (auto `ref_number`) |
| `GET` | `/api/penerimaan` | Menampilkan transaksi (filter `jenis_dana`, `tgl_mulai`, `tgl_selesai`) |
| `GET` | `/api/penerimaan/{id}` | Detail transaksi berdasarkan ID atau `ref_number` |
| `PUT` | `/api/penerimaan/{id}` | Mengubah/mengoreksi data transaksi sebelum dibatalkan |
| `DELETE` | `/api/penerimaan/{id}` | Membatalkan transaksi (*soft delete* status `DIBATALKAN`) |
| `GET` | `/api/laporan/ringkasan` | Total penerimaan per `jenis_dana` dan total keseluruhan |

## Cara Menjalankan Proyek Secara Lokal

### 1. Clone Repositori & Siapkan Environment
```bash
git clone <LINK_GITHUB_KAMU>
cd UAS_INTEGRASI_SISTEM_SYAUQI_202414003
cp .env.example .env