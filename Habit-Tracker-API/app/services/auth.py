from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

# password Hashing
ph = PasswordHasher()

def hash_password(plaintext: str)-> str:
    hashed_password = ph.hash(plaintext)
    return hashed_password


# password match
def match_password(password: str, hashed_password: str)-> bool:
    try:
        ph.verify(hashed_password, password)
        return True
    except VerifyMismatchError:
        return False