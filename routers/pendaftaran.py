from fastapi import APIRouter, Depends
from models.pendaftaran import PendaftaranInput, StatusInput
from services.pendaftaran import daftar_siswa, baca_pendaftar, ubah_status, ringkasan_kuota, cek_status_siswa
from services.dependencies import user_saat_ini
from typing import Literal

router = APIRouter(tags=['pendaftaran'])

@router.post('/pendaftaran')
def daftar(data: PendaftaranInput):
    return daftar_siswa(data.nisn, data.nama, data.asal_sekolah, data.no_hp, data.pilihan_1, data.pilihan_2)

@router.get('/periode/{periode_id}/pendaftaran')
def baca(periode_id: int, status: Literal['menunggu','diterima','ditolak'] | None = None, user_id: int = Depends(user_saat_ini)):
    return baca_pendaftar(periode_id, user_id, status)



@router.put('/pendaftaran/{pendaftar_id}/status')
def ubah(data: StatusInput, pendaftar_id: int, user_id: int = Depends(user_saat_ini)):
    return ubah_status(pendaftar_id, data.status, data.jurusan_diterima, user_id)

@router.get('/periode/{periode_id}/ringkasan')
def ringkasan(periode_id: int, user_id: int = Depends(user_saat_ini)):
    return ringkasan_kuota(periode_id, user_id)

@router.get('/pendaftaran/status')
def status_siswa(nisn: str, periode_id: int):
    return cek_status_siswa(nisn, periode_id)

# from typing import Literal
# dapat di gunakan di fastapi, berfungsi untuk membatasi data yang boleh di input dengan memberikan pilihan