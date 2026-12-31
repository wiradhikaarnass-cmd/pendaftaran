from fastapi import APIRouter, Depends
from models.jurusan import JurusanInput
from services.dependencies import user_saat_ini
from services.jurusan import tambah_jurusan, baca_jurusan, ubah_jurusan, hapus_jurusan, jurusan_dibuka

router = APIRouter(tags=['jurusan'])

@router.post('/periode/{periode_id}/jurusan')
def tambah(periode_id: int, data:JurusanInput, user_id: int = Depends(user_saat_ini)):
    return tambah_jurusan(periode_id, data.jurusan, data.kuota, user_id)

@router.get('/periode/{periode_id}/jurusan')
def baca(periode_id: int, user_id: int = Depends(user_saat_ini)):
    return baca_jurusan(periode_id, user_id)

@router.put('/jurusan/{jurusan_id}')
def ubah(jurusan_id: int, data: JurusanInput, user_id: int = Depends(user_saat_ini)):
    return ubah_jurusan(jurusan_id, data.jurusan, data.kuota, user_id)

@router.delete('/jurusan/{jurusan_id}')
def hapus(jurusan_id: int, user_id: int = Depends(user_saat_ini)):
    return hapus_jurusan(jurusan_id, user_id)

########### FITUR YANG DITAMBAHKAN PALING TERAKHIR ##########
@router.get('/jurusan-dibuka')
def jurusan():
    return jurusan_dibuka()