# Proyek CRUD API - Manajemen User (FastAPI)

Proyek ini adalah implementasi dari sebuah CRUD (Create, Read, Update, Delete) API untuk manajemen data user sebagai bagian dari tugas mata kuliah Kapita Selekta Analitika Data. API ini dibangun menggunakan framework FastAPI dan dirancang untuk memenuhi serangkaian kebutuhan spesifik terkait validasi data dan otorisasi berbasis peran.

## Fitur Utama

- **Operasi CRUD Penuh**: Menyediakan endpoint untuk membuat, membaca (semua dan per-ID), memperbarui, dan menghapus data user.
- **Validasi Data Tingkat Lanjut**: Menggunakan Pydantic untuk memastikan setiap data yang masuk sesuai dengan skema yang ditentukan, termasuk aturan kompleks untuk password (panjang, huruf kapital, huruf kecil, angka, dan karakter khusus).
- **Otorisasi Berbasis Peran (Role-Based)**:
    - `admin`: Memiliki akses penuh ke semua operasi CRUD.
    - `staff`: Hanya bisa membuat akun dan melihat data miliknya sendiri.
- **Autentikasi via Custom Header**: Implementasi mekanisme autentikasi sederhana menggunakan `X-User-ID` dan `X-User-Role` pada header, sesuai dengan larangan penggunaan JWT.
- **Unit Testing Komprehensif**: Dilengkapi dengan serangkaian tes menggunakan `pytest` untuk memverifikasi fungsionalitas setiap endpoint, termasuk skenario sukses dan gagal untuk otorisasi.
- **Struktur Proyek Modular**: Kode diorganisir ke dalam modul-modul terpisah (`routes`, `schemas`) untuk kemudahan pemeliharaan.

## Teknologi yang Digunakan

- **Python 3.10+**
- **FastAPI**: Framework web utama.
- **Uvicorn**: Server ASGI untuk menjalankan aplikasi FastAPI.
- **Pydantic**: Untuk validasi dan manajemen skema data.
- **Pytest**: Untuk menjalankan unit test.
- **HTTPX**: Digunakan oleh `TestClient` FastAPI untuk melakukan request dalam testing.

## Instalasi dan Menjalankan Proyek

Berikut adalah langkah-langkah untuk menjalankan proyek ini di lingkungan lokal.

**1. Clone Repository**
```bash
git clone [URL_REPOSITORY_ANDA]
cd [NAMA_FOLDER_PROYEK]
```

**2. Buat dan Aktifkan Virtual Environment**
- Untuk Windows:
  ```bash
  python -m venv .venv
  .venv\Scripts\activate
  ```
- Untuk macOS/Linux:
  ```bash
  python3 -m venv .venv
  source .venv/bin/activate
  ```

**3. Install Dependencies**
Pastikan virtual environment Anda aktif, lalu install semua library yang dibutuhkan.
```bash
pip install -r requirements.txt
```

**4. Jalankan Development Server**
Gunakan perintah berikut untuk menjalankan server FastAPI dengan fitur auto-reload.
```bash
fastapi dev module/main.py
```
Server akan berjalan di `http://127.0.0.1:8000`. Dokumentasi interaktif API (Swagger UI) tersedia di `http://127.0.0.1:8000/docs`.

## Menjalankan Unit Test

Untuk memastikan semua fungsionalitas berjalan sesuai harapan, jalankan unit test dari folder root proyek.

```bash
pytest -v
```
Semua tes harus berstatus `PASSED`.

## Dokumentasi API Endpoint

Berikut adalah rincian dari setiap endpoint yang tersedia.

| Method | Endpoint               | Deskripsi                                 | Otorisasi                                       |
|--------|------------------------|-------------------------------------------|-------------------------------------------------|
| `POST` | `/users/`              | Membuat user baru.                        | **Publik** (Tidak memerlukan header)            |
| `GET`  | `/users/`              | Mendapatkan daftar semua user.            | **Admin** (Memerlukan header `X-User-Role: admin`)|
| `GET`  | `/users/{user_id}`     | Mendapatkan detail satu user.             | **Admin** atau **Pemilik Akun** |
| `PUT`  | `/users/{user_id}`     | Memperbarui data satu user.               | **Admin** (Memerlukan header `X-User-Role: admin`)|
| `DELETE`| `/users/{user_id}`    | Menghapus satu user.                      | **Admin** (Memerlukan header `X-User-Role: admin`)|

**Catatan:** Untuk endpoint yang memerlukan otorisasi, sertakan header berikut dalam request Anda:
- `X-User-ID`: ID unik dari user yang melakukan request.
- `X-User-Role`: Peran dari user (`admin` atau `staff`).