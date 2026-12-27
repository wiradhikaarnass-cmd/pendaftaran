import os
import psycopg
from dotenv import load_dotenv

load_dotenv()
DATABASE_URL = os.getenv('DATABASE_URL')

def koneksi():
    return psycopg.connect(DATABASE_URL)

def buat_tabel():
    db = koneksi()
    cursor = db.cursor()

    cursor.execute(
        """CREATE TABLE IF NOT EXISTS users(
        id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
        username TEXT NOT NULL UNIQUE,
        password TEXT NOT NULL)
        """
    )

    cursor.execute(
        """CREATE TABLE IF NOT EXISTS periode(
        id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
        user_id INTEGER NOT NULL,
        nama TEXT NOT NULL,
        tahun_ajaran TEXT NOT NULL,
        tanggal_buka DATE NOT NULL,
        tanggal_tutup DATE NOT NULL,
        FOREIGN KEY (user_id) REFERENCES users(id))
        """
    )

    cursor.execute(
        """CREATE TABLE IF NOT EXISTS jurusan(
        id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
        periode_id INTEGER NOT NULL REFERENCES periode(id),
        jurusan TEXT NOT NULL,
        kuota INTEGER NOT NULL CHECk (kuota >= 0),
        UNIQUE(periode_id, jurusan))"""
    )

    cursor.execute(
        """CREATE TABLE IF NOT EXISTS pendaftaran(
        id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
        periode_id INTEGER NOT NULL REFERENCES periode(id),
        nisn TEXT NOT NULL, nama TEXT NOT NULL, asal_sekolah TEXT NOT NULL, no_hp TEXT NOT NULL,
        pilihan_1 INTEGER NOT NULL REFERENCES jurusan(id),
        pilihan_2 INTEGER REFERENCES jurusan(id) CHECK (pilihan_1 != pilihan_2),
        jurusan_diterima INTEGER REFERENCES jurusan(id),
        status TEXT NOT NULL DEFAULT 'menunggu',
        UNIQUE(periode_id, nisn))"""
    )

    db.commit()
    db.close()



# UNIQUE(periode_id, nisn) dibaca: "di satu periode, satu NISN hanya boleh ada satu kali."

# contoh dengan kita membuat kode unique (rak_id, judul) artinya kita membuat syarat bahwa kalau sudah ada rak 1 dengan judul A, 
# maka di rak 1 ini tidak boleh lagi ada buku judul A, namun jika kita menulisnya judul TEXT NOT NULL UNIQUE, 
# itu mengharuskan bahwa tidak boleh ada judul buku yang sama dimanapun trak nya