import hmac
import hashlib
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

# SAME keys for client & server
AES_KEY = b'12345678901234567890123456789012'  # 32 bytes
IV = b'1234567890123456'  # 16 bytes
HMAC_KEY = b'abcdef1234567890abcdef1234567890'

def encrypt_data(data):
    cipher = Cipher(algorithms.AES(AES_KEY), modes.CFB(IV))
    encryptor = cipher.encryptor()
    return encryptor.update(data) + encryptor.finalize()

def decrypt_data(data):
    cipher = Cipher(algorithms.AES(AES_KEY), modes.CFB(IV))
    decryptor = cipher.decryptor()
    return decryptor.update(data) + decryptor.finalize()

def generate_hmac(data):
    return hmac.new(HMAC_KEY, data, hashlib.sha256).hexdigest()

def verify_hmac(data, received_hmac):
    return hmac.compare_digest(generate_hmac(data), received_hmac)