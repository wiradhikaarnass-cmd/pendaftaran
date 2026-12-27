from pydantic import BaseModel, field_validator, model_validator
from datetime import date

class PeriodeInput(BaseModel):
    nama: str
    tahun_ajaran: str
    tanggal_buka: date
    tanggal_tutup: date

    @field_validator('nama', 'tahun_ajaran')  #pengecekan validasinya nanti akan bergantian, soalnya ke2nya menggunakan pengecekan validasi yang sama
    @classmethod
    def cek_teks(cls, nilai):
        if not nilai.strip():
            raise ValueError('nama dan tahun ajaran tidak boleh kosong')
        return nilai.strip()

    @model_validator(mode='after')
    def cek_tanggal(self):
        if self.tanggal_tutup < self.tanggal_buka:
            raise ValueError('tanggal tutup tidak boleh sebelum tanggal buka')
        return self

# alur pemahaman model_validator:
# 1. model_validator digunakan untuk memvaidasi hubungan beberapa field
# 2. dengan mode='after' fungsi model_validator baru dijalankan setelah pydantic memvalidasi semua fieldnya, dan dengan after
#   pula validasi tambahan dilakukan setelah validasi dari pydantic di jalankan
# 3. def dengan parameter self adalah bawaan python, dan dia memungkinkan untuk kita mengakses seluruh field yang ada,
#   namun dalam hal ini kia hanya mengakses field tanggal_tutup dan tanggal_buka, makanya itu alasan kita menggandengkannya dengan self
# 4. return self, Kita mengembalikan seluruh objek PeriodeInput, bukan hanya field yang kita akses.