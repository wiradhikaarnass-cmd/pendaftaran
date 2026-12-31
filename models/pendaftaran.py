from pydantic import BaseModel, field_validator, model_validator

from typing import Literal

class PendaftaranInput(BaseModel):
    nisn : str
    nama : str
    asal_sekolah : str
    no_hp : str
    pilihan_1 : int
    pilihan_2 : int | None = None


    @field_validator('nisn')
    @classmethod
    def cek_nisn(cls, nilai):
        if not nilai.isdigit():
            raise ValueError('nisn harus berupa angka')

        if len(nilai) != 10:
            raise ValueError('nisn tidak boleh kurang atau lebih dari 10 angka')
        return nilai
        
    @field_validator('nama', 'asal_sekolah', 'no_hp')
    @classmethod
    def cek_data(cls, nilai):
        if not nilai.strip():
            raise ValueError('nama, asal sekolah, dan no hp tidak boleh kosong')
        return nilai.strip()

    @model_validator(mode='after')
    def cek_pilihan_jurusan(self):
        if self.pilihan_1 == self.pilihan_2:
            raise ValueError('jurusan pertama yang anda pilih tidak boleh sama dengan jurusan yang kedua')
        return self

class StatusInput(BaseModel):
    status : Literal['menunggu', 'diterima', 'ditolak']
    jurusan_diterima : int | None = None

    @model_validator(mode= 'after')
    def cek_status(self):
        if self.status == 'diterima' and self.jurusan_diterima is None:
            raise ValueError('jurusan_diterima wajib diisi kalau status diterima')
        
        if self.status != 'diterima' and self.jurusan_diterima is not None:
            raise ValueError('jurusan_diterima harus kosong kalau status bukan diterima')
        
        return self