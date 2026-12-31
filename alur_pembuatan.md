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
    - git status (untuk mengecek keadaan file di repo lokal, apakah proyek kita ini sudah memiliki repository di github atau belum, jika belum maka: )
    - buat file di explorer lebih dulu bernama .gitignore  (untuk menandai file penting yang tidak boleh di publish, yaitu: .env venv/ __pycache__/ *.pyc )
    - git init (untuk menandai semua folder dan file di explorer, terkecuali yang sudah di kecualikan)
    - git status (lakukan lagi untuk memeriksa kembali, apakah file yang tidak ingin di publish sudah di beri tanda oleh git)
    - git add .  (untuk memilih file yang ingin di disimpan di git)
    - git commit -m "nama untuk versi saat ini, yaitu yang ingin di simpan"  (untuk menyimpan file yang telah ditandai)
    - git branch -M main
    - lalu masuk ke akun github lalu buat new repository, nonaktifkan README, setelah dibuat, salin url repository tersebut
    - git remote add origin <tempel url yang telah disalin>
    - git push -u origin main  (jika telah muncul kalimat done, maka push telah sukses)

4. pembuatan fitur untuk tabel periode
    - folder database, membuat tabel periode
    - folder models, membuat validator untuk data yang akan di input ke database, sekaligus yang di input di endpoint nanti
    - folder services, membuat function untuk dijadikan sebagai fitur di endpoint, tambah, ubah, hapus, baca
    - folder routers, membuat endpoint sesuai function yang ada di folder services
    - lakukan git commit
        git add .
        git commit -m "apa yang diubah"
        git push

5. pembuatan fitur untuk tabel jurusan
    - folder database, membuat tabel jurusan, beserta penambahan check dan unique
    - folder models, membuat validator, sebagai satpam sebelum data diinput ke database
    - folder services, membuat function untuk di jadikan fitur di endpoint, tambah, ubah, hapus, baca
        |_> khusus ubah_jurusan dan hapus_jurusan, kita menggunakan kode:
            SELECT jurusan.id FROM jurusan
            JOIN periode ON jurusan.periode_id = periode.id
            WHERE jurusan.id = %s AND periode.user_id = %s
            sebagai pengecekan kepemilikan: memastikan jurusan yang mau diubah
            atau dihapus berada di periode milik user yang login.
            JOIN dipakai karena tabel jurusan tidak punya kolom user_id.
    - folder routers, membuat endpoint untuk tabel jurusan
    - lakukan git commit

6. pembuatan tabel pendaftaran beserta fiturnya
    - folder database, membuat tabel pendaftaran, beserta penambahan check, unique dengan 2 pertimbangan, dan default mode
    - folder models, membuat validator, sebagai satpam sebelum data diinput ke database
    - folder services, membuat fitur daftar_siswa dan fitur membaca data pendaftar(fitur untuk admin melihat daftar pendaftar di periode tertentu)
    - folder models, membuat validator khusus untuk ubah data pendaftar
    - folder services, membuat function untuk fitur ubah_status (fitur untuk admin menerima pendaftar), fitur ringkasa_kuota(fitur untuk admin melihat kuota yang tersisa di masing masing jurusan dari periode tertenu), fitur cek_sstatus_siswa(fitur bagi pendaftar untuk melihat statusnya diterima/tidak),
    - folder router, membuat endpoint untuk fitur yang ada di services

7. perbaikan perbaikan kecil
    - folder services, membuat 1 function tanpa parameter di file jurusan agar pendaftar(selain admin) bisa malihat daftar jurusan di periode yang sedang buka
    - folder routers, membuat endpoint untuk fitur tersebut
    - folder services, menambahkan kode di file .env dan file register, membuat agar tidak semua orang dapat membuat akun admin
    - buat file requirements.txt, lalu jalankan <pip freeze> di terminal tempat venv di jalankan, hasil dari kode tersebut di salin lalu di paste ke file requirements
    - buat file .env.example, lalu tulis nama variabel yang sama di .env dengan value yang berbeda(penjelasan dari value yang ada di .env)
    - lakukan git commit




=================================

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

di kode ini, kita melakukan pengecekan juga di database postgresql sehingga tidak ada bug yang terjadi, seperti masalah di atas, sehingga, jika token tersebut tidak di temukan di database, dia akan di tolak
=============================================== 

[bug:] -> muncul ketika aku ingin menghapus suatu periode namun periode tersebut memiliki jurusan, begitu pula jurusan yang memiliki pendaftar terhadap jurusan tersebut
alasan terjadinya bug tersebut ialah, karna baris id pada tabel periode adalah sebuah rujukan(dirujuk) untuk tabel jurusan, sehingga jika baris id di tabel periode di hapus dalam keadaan dia masih sebagai referensi dari tabel jurusan yang dimana tabel jurusan ini memiliki data, akan memunculkan error

singkatnya:
Periode tidak bisa dihapus karena masih ada jurusan yang merujuk ke id-nya.

[solusi:]
except psycopg.errors.ForeignKeyViolation:
    raise HTTPException(status_code=409, detail= 'periode ini masih memiliki jurusan, hapus jurusannya terlebih dulu')

[penjelasan:]
except  -> berfungsi untuk menangkap berbagai macam error 
psycopg.errors.ForeignKeyViolation:  -> mengerucutkan jenis error yang harus di tangkap oleh except
raise HTTPException() -> melempar pesan ke user tentang error yang terjadi
===============================================