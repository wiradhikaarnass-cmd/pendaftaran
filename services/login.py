from fastapi import HTTPException
from database.connect import koneksi
from services.security_hash import cek_hash
from services.token_services import buat_token

def cek_akun(username, password):
    db = koneksi()
    cursor = db.cursor()

    try:
        cursor.execute(
            "SELECT id, password FROM users WHERE username = %s",
            (username,)
        )
        pengecekan = cursor.fetchone()

        if pengecekan is None:
            raise HTTPException(status_code= 401, detail= 'username atau password anda salah')

        if cek_hash(password, pengecekan[1]):
            return buat_token(pengecekan[0])

        raise HTTPException(status_code= 401, detail= 'username atau password anda salah')

    finally:
        db.close()

