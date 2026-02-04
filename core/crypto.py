import base64
import hashlib
from cryptography.fernet import Fernet

def derive_key(password: str) -> bytes:
    """Derives a valid 32-byte URL-safe base64 key from a password."""
    digest = hashlib.sha256(password.encode()).digest()
    return base64.urlsafe_b64encode(digest)

def generate_key():
    return Fernet.generate_key()

def encrypt_message(message: str, key: bytes) -> bytes:
    cipher = Fernet(key)
    return cipher.encrypt(message.encode())

def decrypt_message(token: bytes, key: bytes) -> str:
    cipher = Fernet(key)
    return cipher.decrypt(token).decode()
