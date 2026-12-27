from pydantic import BaseModel, field_validator, model_validator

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