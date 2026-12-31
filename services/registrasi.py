import os
import psycopg
from dotenv import load_dotenv
from fastapi import HTTPException
from database.connect import koneksi
from services.security_hash import buat_hash

load_dotenv()

def buat_akun(username, password):
    if os.getenv('BUKA_REGISTRASI') != 'ya':
        raise HTTPException(status_code=403, detail='registrasi tertutup')

    db = koneksi()
    cursor = db.cursor()

    password_hash = buat_hash(password)

    try:
        cursor.execute(
            "INSERT INTO users (username, password) VALUES(%s, %s)",
            (username, password_hash.decode())
        )
        db.commit()
        return 'akun berhasil dibuat'

    except psycopg.errors.UniqueViolation:
        raise HTTPException (status_code=409, detail='username telah digunakan')

    finally:
        db.close()