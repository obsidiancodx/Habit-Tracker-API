from argon2 import PasswordHasher
from app.schemas import Users

# password Hashing
ph = PasswordHasher()

def hash_password(plaintext: str)-> str:
    hashed_password = ph.hash(plaintext)
    return hashed_password