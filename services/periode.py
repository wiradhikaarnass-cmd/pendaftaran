from database.connect import koneksi
from fastapi import HTTPException
from psycopg.rows import dict_row
import psycopg

def tambah_periode(user_id, nama, tahun_ajaran, tanggal_buka, tanggal_tutup):
    db = koneksi()
    cursor = db.cursor()

    try:
        cursor.execute("INSERT INTO periode (user_id, nama, tahun_ajaran, tanggal_buka, tanggal_tutup) VALUES (%s, %s, %s, %s, %s)",
        (user_id, nama, tahun_ajaran, tanggal_buka, tanggal_tutup))

        db.commit()
        return 'data berhasil ditambahkan'
    
    finally:
        db.close()

def ubah_periode(user_id, id_periode, nama, tahun_ajaran, tanggal_buka, tanggal_tutup):
    db = koneksi()
    cursor = db.cursor()

    try:
        cursor.execute(
            "UPDATE periode SET nama= %s, tahun_ajaran= %s, tanggal_buka= %s, tanggal_tutup= %s WHERE id = %s AND user_id = %s",
            (nama, tahun_ajaran, tanggal_buka, tanggal_tutup, id_periode, user_id)
        )
        db.commit()

        if cursor.rowcount == 0:
            raise HTTPException(status_code= 404, detail= 'data tidak ditemukan')

        return 'berhasil diubah'

    finally: 
        db.close()

def hapus_periode(user_id, id_periode):
    db = koneksi()
    cursor = db.cursor()

    try:
        cursor.execute("DELETE FROM periode WHERE id = %s AND user_id = %s",
        (id_periode, user_id))
        db.commit()

        data = cursor.rowcount

        if data == 0:
            raise HTTPException (status_code=404, detail='data tidak ditemukan')

        return {'id_periode':id_periode, 'pesan':'data berhasil dihapus'}
    
    except psycopg.errors.ForeignKeyViolation:
        raise HTTPException(status_code=409, detail='periode ini masih memiliki jurusan, hapus jurusannya terlebih dulu')

    finally:
        db.close()

def baca_periode(user_id):
    db = koneksi()
    cursor = db.cursor(row_factory=dict_row)

    try:
        cursor.execute("SELECT * FROM periode WHERE user_id = %s ORDER BY tanggal_buka ASC",
        (user_id,))

        data = cursor.fetchall()

        return data

    finally:
        db.close()
