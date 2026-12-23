from fastapi import APIRouter, Depends
from models.periode import PeriodeInput
from services.dependencies import user_saat_ini
from services.periode import tambah_periode, baca_periode, ubah_periode, hapus_periode

router = APIRouter(prefix='/periode', tags=['periode'])

@router.post('')
def tambah (data: PeriodeInput, user_id: int = Depends(user_saat_ini)):
    return tambah_periode(user_id, data.nama, data.tahun_ajaran, data.tanggal_buka, data.tanggal_tutup)   

@router.get('')
def lihat (user_id: int = Depends(user_saat_ini)):
    return baca_periode(user_id)

@router.put('/{id_periode}')
def ubah (id_periode: int, data: PeriodeInput, user_id: int = Depends(user_saat_ini)):
    return ubah_periode(user_id, id_periode, data.nama, data.tahun_ajaran, data.tanggal_buka, data.tanggal_tutup)

@router.delete('/{id_periode}')
def hapus (id_periode: int, user_id: int = Depends(user_saat_ini)):
    return hapus_periode(user_id, id_periode)