from pydantic import BaseModel, field_validator

class JurusanInput(BaseModel):
    jurusan: str
    kuota: int 

    @field_validator('jurusan')
    @classmethod
    def cek_nama_jurusan(cls, nilai):
        if not nilai.strip():
            raise ValueError('nama jurusan tidak boleh kosong, silahkan pilih jurusan anda')
        return nilai.strip()

    @field_validator('kuota')
    @classmethod
    def cek_kuota(cls, nilai):
        if nilai < 0:
            raise ValueError ('kuota tidak boleh minus')
        return nilai

