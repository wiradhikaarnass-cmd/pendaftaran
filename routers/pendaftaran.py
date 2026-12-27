from fastapi import APIRouter, Depends
from models.pendaftaran import PendaftaranInput
from services.pendaftaran import daftar_siswa, baca_pendaftar
from services.dependencies import user_saat_ini

router = APIRouter(tags=['pendaftaran'])

@router.post('/pendaftaran')
def daftar(data: PendaftaranInput):
    return daftar_siswa(data.nisn, data.nama, data.asal_sekolah, data.no_hp, data.pilihan_1, data.pilihan_2)

@router.get('/periode/{periode_id}/pendaftaran')
def baca(periode_id: int, user_id: int = Depends(user_saat_ini)):
    return baca_pendaftar(periode_id, user_id)