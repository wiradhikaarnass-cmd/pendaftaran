import psycopg
from fastapi import HTTPException
from database.connect import koneksi
from services.security_hash import buat_hash

def buat_akun(username, password):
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