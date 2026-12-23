# alur pembuatan proyek:
1. Registrasi
    - folder database, koneksi ke database dan pembuatan tabel users
    - folder services, pembuatan hash dan insert akun ke tabel users
    - folder models, pembuatan BaseModel untuk endpoint (memberikan klasifikasi untuk data yang dimasukan di endpoint nanti)
    - folder router, pembuatan endpoint untuk registrasi di fastAPI

2. Login
    - folder services, pembuatan cek hash, sekaligus pembuatan token, setelah kedua itu, select tabel users untuk aktivasi login
    - folder services, pembuatan dependencies (disini kita melakukan pengecekan token)
    - folder router, pembuatan endpoint login (sekaligus di endpoint ini kita akan mendapatkan kode dari token kita, fungsinya
    menentukan berapa lama waktu yang ditetapkan untuk user berada dalam sebuah web atau aplikasi, dan itu semua adalah fungsi dari pembuatan jwt_token), lalu pembutan enpoint untuk melihat user id dari akun kita

3. push ke git
    - setelah kedua fitur tersebut sudah berjalan tanpa bug, saatnya nge push ke github, jalankan kodenya di terminal proyek
    - git status (untuk mengecek apakah proyek kita ini sudah memiliki repository di github atau belum, jika belum maka: )
    - buat file di explorer lebih dulu bernama .gitignore  (untuk menandai file penting yang tidak boleh di publish, yaitu: .env venv/ __pycache__/ *.pyc )
    - git init (untuk menandai semua folder dan file di explorer, terkecuali yang sudah di kecualikan)
    - git status (lakukan lagi untuk memeriksa kembali, apakah file yang tidak ingin di publish sudah di beri tanda oleh git)
    - git add .  (untuk menyimpan apa yang telah di tandai di git)
    - git commit -m "nama untuk versi saat ini, yaitu yang ingin di simpan"
    - git branch -M main
    - lalu masuk ke akun github lalu buat new repository, nonaktifkan README, setelah dibuat, salin url repository tersebut
    - git remoted add origin <tempel url yang telah disalin>
    - git push -u origin main  (jika telah muncul kalimat done, maka push telah sukses)

4. pembuatan fitur untuk tabel periode
    - folder database, membuat tabel periode
    - folder models, membuat validator untuk data yang akan di input ke database, sekaligus yang di input di endpoint nanti
    - folder services, membuat function untuk dijadikan sebagai fitur di endpoint, tambah, ubah, hapus, baca
    - folder router, membuat endpoint sesuai function yang ada di folder services




[bug:] -> muncul saat pengecekan fitur login 
ada sesuatu yang menarik nih, kan aku sudah menyalin token dari user id 6, lalu di postgre aku menghapus data dari user id tersebut, namun saat aku memasukan ulang token yang sudah kusalin itu yang datanya telah ku hapus di postgre, termial tetap membacanya sebagai data yang ada dengan kode 200, dan di details endpoint menunjukan user id dari akun tersebut

alasan terjadinya:
user_saat_ini hanya memeriksa tiga hal dari token: tanda tangannya asli (pakai JWT_SECRET), belum kedaluwarsa, dan isi sub-nya. Ia tidak pernah bertanya ke database apakah user 6 masih ada. Token itu sendiri yang menjadi bukti identitas, jadi selama masih berlaku (60 menit), ia tetap sah di mata server.

[solusi:]
from database.connect import koneksi

def user_saat_ini(kredensial: HTTPAuthorizationCredentials = Depends(skema)):
    data = cek_token(kredensial.credentials)
    if data is None:
        raise HTTPException(status_code=401, detail='token tidak valid atau sudah kadaluarsa')

    user_id = int(data['sub'])

    db = koneksi()
    cursor = db.cursor()
    try:
        cursor.execute("SELECT 1 FROM users WHERE id = %s", (user_id,))
        if cursor.fetchone() is None:
            raise HTTPException(status_code=401, detail='token tidak valid atau sudah kadaluarsa')
    finally:
        db.close()

    return user_id

di kode ini, kita mengecek nya juga di database sehingga tidak ada bug yang seperti masalah di atas