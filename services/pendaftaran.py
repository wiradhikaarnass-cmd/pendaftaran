from database.connect import koneksi
from fastapi import HTTPException
from psycopg.rows import dict_row
import psycopg

def daftar_siswa(nisn, nama, asal_sekolah, no_hp, pilihan_1, pilihan_2):
    db = koneksi()
    cursor = db.cursor()

# --> putaran 1 (periode)
# tujuan putaran pertama ini adalah, ingin mengetahui siswa ingin memilih jurusan apa, 
# lalu sistem melihat periode yang ada di jurusan tersebut, lalu mengecek tanggal nya

    try:
        cursor.execute(
            """SELECT jurusan.periode_id FROM jurusan
            JOIN periode ON jurusan.periode_id = periode.id
            WHERE jurusan.id = %s
            AND CURRENT_DATE BETWEEN periode.tanggal_buka AND periode.tanggal_tutup""",
            (pilihan_1,)
        )

        hasil = cursor.fetchone()
        if hasil is None:
            raise HTTPException(status_code=404, detail='jurusan(pilihan_1) tidak tersedia atau pendaftaran sedang tutup')

        periode_id = hasil[0] # karna di putaran pertama ini sistem mengecek periode dari jurusan yang kita ambil, maka disini
                            # kita ambil data periode tersebut lalu simpan 
        
#  --> putaran 2 (jurusan ada/tidak)
# sistem hanya ingin mengecek apakah jurusan yang dimasukkan siswa ada di tabel jurusan atau tidak
        if pilihan_2 is not None:
            cursor.execute("SELECT id FROM jurusan WHERE id = %s AND periode_id = %s",
            (pilihan_2, periode_id))  # kita mengambil periode_id yang sama dengan pilihan_1 di atas

            if cursor.fetchone() is None:
                raise HTTPException(status_code=404, detail='jurusan pilihan kedua tidak tersedia di periode ini')

        for jurusan_id in (pilihan_1, pilihan_2):
            if jurusan_id is None:
                continue
            
            cursor.execute("SELECT kuota FROM jurusan WHERE id = %s", (jurusan_id,))
            kuota = cursor.fetchone()[0]

            cursor.execute("SELECT COUNT(*) FROM pendaftaran WHERE jurusan_diterima = %s AND status = 'diterima'",
            (jurusan_id,))
            diterima = cursor.fetchone()[0]

            if diterima >= kuota:
                raise HTTPException(status_code=409, detail='kuota untuk jurusan tersebut telah penuh')

        cursor.execute(
            """INSERT INTO pendaftaran (periode_id, nisn, nama, asal_sekolah, no_hp, pilihan_1, pilihan_2)
            VALUES (%s, %s, %s, %s, %s, %s, %s)""",
            (periode_id, nisn, nama, asal_sekolah, no_hp, pilihan_1, pilihan_2)
        )
        db.commit()
        return 'pendaftaran berhasil'

    except psycopg.errors.UniqueViolation:
        raise HTTPException(status_code=409, detail='NISN tersebut sudah terdaftar di periode ini')

    finally:
        db.close()


def baca_pendaftar(periode_id, user_id):
    db = koneksi()
    cursor = db.cursor(row_factory= dict_row)

    try:
        cursor.execute("SELECT id FROM periode WHERE id = %s AND user_id = %s",
        (periode_id, user_id))

        if cursor.fetchone() is None:
            raise HTTPException(status_code=404, detail='periode tidak ditemukan')

        cursor.execute("SELECT * FROM pendaftaran WHERE periode_id = %s ORDER BY id DESC",
        (periode_id,))

        return cursor.fetchall()

    finally: 
        db.close()