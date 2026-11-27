import hashlib
import hmac

ITERATIONS = 100000

def derive_auth_key(password,salt,ITERATIONS):
    password_bytes = password.encode()


    derived_key = hashlib.pbkdf2_hmac(
    'sha256',
    password_bytes,
    salt,
    ITERATIONS)

    return derived_key

def verify_master_password(password,saved_hash,salt,ITERATIONS):
    entered_hash = derive_auth_key(password,salt,ITERATIONS)
    return hmac.compare_digest(entered_hash,saved_hash)
