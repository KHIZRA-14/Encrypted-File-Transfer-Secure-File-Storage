import os
import hashlib
import hmac
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import padding

# 32 bytes = AES-256
AES_KEY = hashlib.sha256(b"supersecretpassword").digest()
HMAC_KEY = hashlib.sha256(b"hmacsecret").digest()

def encrypt_data(data):
    iv = os.urandom(16)
    cipher = Cipher(algorithms.AES(AES_KEY), modes.CBC(iv), backend=default_backend())
    encryptor = cipher.encryptor()

    padder = padding.PKCS7(128).padder()
    padded_data = padder.update(data) + padder.finalize()

    ciphertext = encryptor.update(padded_data) + encryptor.finalize()

    mac = hmac.new(HMAC_KEY, iv + ciphertext, hashlib.sha256).digest()

    return iv + ciphertext + mac


def decrypt_data(encrypted_data):
    iv = encrypted_data[:16]
    mac = encrypted_data[-32:]
    ciphertext = encrypted_data[16:-32]

    expected_mac = hmac.new(HMAC_KEY, iv + ciphertext, hashlib.sha256).digest()

    if not hmac.compare_digest(mac, expected_mac):
        raise Exception("Integrity check failed!")

    cipher = Cipher(algorithms.AES(AES_KEY), modes.CBC(iv), backend=default_backend())
    decryptor = cipher.decryptor()

    padded_data = decryptor.update(ciphertext) + decryptor.finalize()

    unpadder = padding.PKCS7(128).unpadder()
    data = unpadder.update(padded_data) + unpadder.finalize()

    return data