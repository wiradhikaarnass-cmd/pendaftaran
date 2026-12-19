from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from services.token_services import cek_token

skema = HTTPBearer()

def user_saat_ini(kredensial: HTTPAuthorizationCredentials = Depends(skema)):
    data = cek_token(kredensial.credentials)
    if data is None:
        raise HTTPException(status_code=401, detail='token tidak valid atau sudah kadaluarsa')
    return int(data['sub'])