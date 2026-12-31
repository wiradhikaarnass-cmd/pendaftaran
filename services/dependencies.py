from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from services.token_services import cek_token
from database.connect import koneksi

skema = HTTPBearer()

def user_saat_ini(kredensial: HTTPAuthorizationCredentials = Depends(skema)):
    data = cek_token(kredensial.credentials)
    if data is None:
        raise HTTPException(status_code=401, detail='token tidak valid atau sudah kadaluarsa')
    
    user_id = int(data['sub'])

    db = koneksi()
    cursor = db.cursor()

    try:
        cursor.execute("SELECT 1 FROM users WHERE id = %s", (user_id,))
        if cursor.fetchone() is None:
            raise HTTPException(status_code=401, detail='token tidak valid atau sudah kadaluarsa')

    finally:
        db.close()

    return user_id