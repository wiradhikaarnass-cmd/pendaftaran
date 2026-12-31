# Sistem Pendaftaran Sekolah (Backend API)

API untuk penerimaan siswa baru. Admin mengatur periode dan jurusan, calon siswa mendaftar dan mengecek status secara online tanpa login.

## Fitur

**Admin**
- Registrasi (bisa ditutup) dan login dengan token JWT
- Kelola periode pendaftaran dan jurusan beserta kuotanya
- Melihat pendaftar, dengan filter status
- Menerima atau menolak pendaftar sesuai pilihan dan kuota
- Ringkasan kuota per jurusan (terisi dan sisa)

**Calon siswa**
- Melihat jurusan yang sedang dibuka
- Mendaftar dengan maksimal 2 pilihan jurusan
- Cek status pendaftaran dengan NISN

## Teknologi

FastAPI, PostgreSQL, psycopg, Pydantic, PyJWT, bcrypt

## Cara menjalankan

Butuh Python 3.10 ke atas dan PostgreSQL. Perintah di bawah untuk CMD di Windows, dijalankan di folder yang berisi `main.py`.

1. Buat database kosong di pgAdmin.
2. Buat dan aktifkan virtual environment:
   ```
   python -m venv venv
   venv\Scripts\activate
   ```
3. Pasang library:
   ```
   pip install -r requirements.txt
   ```
4. Salin `.env.example`, lalu isi nilainya:
   ```
   copy .env.example .env
   ```
   | Variabel | Isi |
   |---|---|
   | `DATABASE_URL` | alamat database PostgreSQL |
   | `JWT_SECRET` | teks acak yang panjang |
   | `BUKA_REGISTRASI` | `ya` untuk membuka registrasi admin |
5. Jalankan:
   ```
   uvicorn main:app --reload
   ```
6. Buka dokumentasi interaktif di http://127.0.0.1:8000/docs

Tabel dibuat otomatis saat aplikasi pertama kali dijalankan.

## Membuat admin pertama

1. Isi `BUKA_REGISTRASI=ya`, lalu jalankan aplikasi.
2. Daftar lewat `POST /registrasi`.
3. Ubah menjadi `BUKA_REGISTRASI=tidak`, lalu jalankan ulang aplikasi.
4. Login lewat `POST /login`, salin tokennya, lalu tempel di tombol **Authorize**.

## Daftar endpoint

| Method | Alamat | Token | Fungsi |
|---|---|---|---|
| POST | `/registrasi` | tidak | buat akun admin (jika dibuka) |
| POST | `/login` | tidak | login, menghasilkan token |
| GET | `/me` | ya | cek akun yang login |
| POST | `/periode` | ya | tambah periode |
| GET | `/periode` | ya | daftar periode |
| PUT | `/periode/{id_periode}` | ya | ubah periode |
| DELETE | `/periode/{id_periode}` | ya | hapus periode |
| POST | `/periode/{periode_id}/jurusan` | ya | tambah jurusan |
| GET | `/periode/{periode_id}/jurusan` | ya | daftar jurusan |
| PUT | `/jurusan/{jurusan_id}` | ya | ubah jurusan |
| DELETE | `/jurusan/{jurusan_id}` | ya | hapus jurusan |
| GET | `/jurusan_dibuka` | tidak | jurusan yang sedang dibuka |
| POST | `/pendaftaran` | tidak | daftar sebagai siswa |
| GET | `/pendaftaran/status?nisn=...&periode_id=...` | tidak | cek status |
| GET | `/periode/{periode_id}/pendaftaran?status=...` | ya | daftar pendaftar |
| PUT | `/pendaftaran/{pendaftar_id}/status` | ya | terima atau tolak pendaftar |
| GET | `/periode/{periode_id}/ringkasan` | ya | ringkasan kuota |

## Aturan utama

- Pendaftaran hanya bisa dilakukan saat periode sedang buka.
- Satu NISN hanya sekali per periode.
- Jurusan yang kuotanya sudah penuh tidak bisa dipilih. Kuota terisi saat admin menerima pendaftar.
- Admin hanya bisa mengelola data miliknya sendiri.