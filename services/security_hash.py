import bcrypt

def buat_hash(password):
    salt = bcrypt.gensalt()
    password_hash = bcrypt.hashpw(password.encode(), salt)

    return password_hash

def cek_hash(password, password_hash):
    return bcrypt.checkpw(password.encode(), password_hash.encode())

