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


def baca_pendaftar(periode_id, user_id, status):
    db = koneksi()
    cursor = db.cursor(row_factory= dict_row)

    try:
        cursor.execute("SELECT id FROM periode WHERE id = %s AND user_id = %s",
        (periode_id, user_id))

        if cursor.fetchone() is None:
            raise HTTPException(status_code=404, detail='periode tidak ditemukan')

        if status is None:
            cursor.execute("SELECT * FROM pendaftaran WHERE periode_id = %s ORDER BY id",
            (periode_id,))

        else:
            cursor.execute("SELECT * FROM pendaftaran WHERE periode_id = %s AND status = %s ORDER BY id",
            (periode_id, status))

        return cursor.fetchall()

    finally: 
        db.close()


def ubah_status(pendaftar_id, status, jurusan_diterima, user_id):
    db = koneksi()
    cursor = db.cursor()

    try:
        # alur 1 -> apakah pendaftar dengan id ini ada?
        cursor.execute(
            """SELECT pendaftaran.pilihan_1, pendaftaran.pilihan_2 FROM pendaftaran
            JOIN periode ON pendaftaran.periode_id = periode.id
            WHERE pendaftaran.id = %s AND periode.user_id = %s""",
            (pendaftar_id, user_id)
        )

        hasil = cursor.fetchone()
        if hasil is None:
            raise HTTPException(status_code=404, detail='data pendaftar tidak ditemukan')

        # alur 2 -> apa jurusan yang dipilih pendaftar (menangkap error jika jurusan yang diterima berbeda dengan yang dipilih)
        if status == 'diterima' and jurusan_diterima not in (hasil[0], hasil[1]):
            raise HTTPException(status_code=409, detail='jurusan tersebut bukan pilihan pendaftar')

        # alur 3 -> menghitung pendaftar yang diterima lalu membandingkannya dengan kuota yang ada
        if status == 'diterima':
            cursor.execute("SELECT kuota FROM jurusan WHERE id = %s", (jurusan_diterima,))
            kuota = cursor.fetchone()[0]

            cursor.execute("SELECT COUNT(*) FROM pendaftaran WHERE jurusan_diterima = %s AND id <> %s",
            (jurusan_diterima, pendaftar_id))
            diterima = cursor.fetchone()[0]

            if diterima >= kuota:
                raise HTTPException(status_code=409, detail='kuota untuk jurusan tersebut sudah penuh')

        cursor.execute("UPDATE pendaftaran SET status = %s, jurusan_diterima = %s WHERE id = %s",
        (status, jurusan_diterima, pendaftar_id))
        db.commit()

        return 'status berhasil di ubah'

    finally:
        db.close()


def ringkasan_kuota(periode_id, user_id):
    db = koneksi()
    cursor = db.cursor(row_factory= dict_row)

    try:
        cursor.execute("SELECT id FROm periode WHERE id = %s AND user_id = %s",
        (periode_id, user_id))
        admin = cursor.fetchone()

        if admin is None:
            raise HTTPException(status_code=404, detail='periode tidak di temukan')

        cursor.execute("SELECT id, jurusan, kuota FROM jurusan WHERE periode_id = %s", (periode_id,))
        daftar = cursor.fetchall()

        for j in daftar:
            cursor.execute("SELECT COUNT(*) AS terisi FROM pendaftaran WHERE jurusan_diterima = %s", (j['id'],))
            j['terisi'] = cursor.fetchone()['terisi']
            j['sisa'] = j['kuota'] - j['terisi']

        return daftar

    finally:
        db.close()

def cek_status_siswa(nisn, periode_id):
    db = koneksi()
    cursor = db.cursor(row_factory= dict_row)
    
    try:
        cursor.execute(
            """SELECT pendaftaran.nama, pendaftaran.status, jurusan.jurusan FROM pendaftaran
            LEFT JOIN jurusan ON pendaftaran.jurusan_diterima = jurusan.id
            WHERE pendaftaran.nisn = %s AND pendaftaran.periode_id = %s""",
            (nisn, periode_id)
        )
        data = cursor.fetchone()

        if data is None:
            raise HTTPException(status_code=404, detail='pendaftar dengan nisn tersebut di periode ini tidak ditemukan')
        return data 

    finally:
        db.close()
