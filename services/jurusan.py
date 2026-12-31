import psycopg
from psycopg.rows import dict_row
from database.connect import koneksi
from fastapi import HTTPException

def tambah_jurusan(periode_id, jurusan, kuota, user_id):
    db = koneksi()
    cursor = db.cursor()

    try:
        cursor.execute("SELECT id FROM periode WHERE id = %s AND user_id = %s",
        (periode_id, user_id))
        
        if cursor.fetchone() is None:
            raise HTTPException(status_code=404, detail='data tidak ditemukan')
        
        cursor.execute("INSERT INTO jurusan (periode_id, jurusan, kuota) VALUES (%s, %s, %s)",
        (periode_id, jurusan, kuota))

        db.commit()
        return 'jurusan berhasil di tambahkan'
        
    except psycopg.errors.UniqueViolation:
        raise HTTPException(status_code=409, detail='jurusan tersebut sudah ada di periode ini')

    finally:
        db.close()

def ubah_jurusan(jurusan_id, jurusan, kuota, user_id):
    db = koneksi()
    cursor = db.cursor()

    try:
        cursor.execute(
            """SELECT jurusan.id FROM jurusan 
            JOIN periode ON jurusan.periode_id = periode.id
            WHERE jurusan.id = %s AND periode.user_id = %s""",
            (jurusan_id, user_id)
        )

        if cursor.fetchone() is None:
            raise HTTPException(status_code=404, detail='data tidak ditemukan')

        cursor.execute("UPDATE jurusan SET jurusan = %s, kuota = %s WHERE id = %s",
        (jurusan, kuota, jurusan_id))

        db.commit()
        return 'data berhasil diubah'

    except psycopg.errors.UniqueViolation:
        raise HTTPException(status_code=409, detail='nama jurusan sudah ada di periode ini')

    finally:
        db.close()

# jadi mungkin seperti ini yah, pilih kolom id tabel jurusan dari tabel jurusan,
# sambungkan antara tabel periode dan tabel jurusan kolom periode_id dengan tabel periode kolom id,
# ambil hanya baris tabel jurusan kolom id = .. dan tabel periode kolom user_id = ..

def hapus_jurusan(jurusan_id, user_id):
    db = koneksi()
    cursor = db.cursor()

    try:
        cursor.execute(
            """SELECT jurusan.id FROM jurusan
            JOIN periode ON jurusan.periode_id = periode.id
            WHERE jurusan.id = %s AND periode.user_id = %s""",
            (jurusan_id, user_id)
        )

        if cursor.fetchone() is None:
            raise HTTPException(status_code=404, detail='data tidak ditemukan')
        
        cursor.execute("DELETE FROM jurusan WHERE id = %s",
        (jurusan_id,))

        db.commit()
        return 'nama jurusan berhasil di hapus'
    
    except psycopg.errors.ForeignKeyViolation:
        raise HTTPException(status_code=409, detail='jurusan tidak dapat di hapus karna sudah dipilih oleh pendaftar')
    
    finally:
        db.close()

def baca_jurusan(periode_id, user_id):
    db = koneksi()
    cursor = db.cursor(row_factory= dict_row)

    try:
        cursor.execute("SELECT id FROM periode WHERE id = %s AND user_id = %s",
        (periode_id, user_id))

        if cursor.fetchone() is None:
            raise HTTPException(status_code=404, detail='periode tidak ditemukan')

        cursor.execute("SELECT * FROM jurusan WHERE periode_id = %s",
        (periode_id,))

        return cursor.fetchall()

    finally:
        db.close()


############ FITUR TAMBAHAN YANG DI KERJAKAN PALING TERAKHIR ###################

def jurusan_dibuka():
    db = koneksi()
    cursor = db.cursor(row_factory= dict_row)

    try:
        cursor.execute(
            """SELECT jurusan.id, jurusan.jurusan, jurusan.periode_id, periode.nama FROM jurusan
            JOIN periode ON jurusan.periode_id = periode.id
            WHERE CURRENT_DATE BETWEEN periode.tanggal_buka AND periode.tanggal_tutup"""
        )
        return cursor.fetchall()

    finally: 
        db.close()
