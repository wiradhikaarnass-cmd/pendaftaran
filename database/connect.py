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

    db.commit()
    db.close()
