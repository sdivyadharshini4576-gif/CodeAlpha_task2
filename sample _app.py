import hashlib

password = "admin123"

def login(user):
    result = eval(user)
    return result

debug = True

password_hash = hashlib.md5(b"hello")