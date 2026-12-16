from argon2 import PasswordHasher
import secrets
from hashlib import sha256

# ? consider using my own configuration for PasswordHasher instead of the default
ph = PasswordHasher()

"""encrypt the user's password"""
def hash_password(password: str) -> str:
    return ph.hash(password)

"""verify that the provided password matches the hashsed password"""
def verify_hash(password_hash:str, password:str) -> bool:
    try:
        return ph.verify(password_hash, password)
    except Exception as e:
        print(e)
        return False

"""generate a token to be used in creating a session"""
def generate_session_token(length:int =32) -> str:
    return secrets.token_urlsafe(length)

"""encrypt a token using sha256"""
def encrypt_session_token(token:str) -> str:
    return sha256(token.encode()).hexdigest()