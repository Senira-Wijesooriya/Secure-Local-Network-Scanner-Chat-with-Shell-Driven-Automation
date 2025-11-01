# crypto.py
# Handles all encryption and decryption using AES-256 GCM.

from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.backends import default_backend
import os

# This is the file where the key will be stored.
KEY_FILE = "chat.key"

def get_key():
    """
    Generates or retrieves the AES key.
    In a real app, this key would be managed much more securely.
    For this simple project, we generate it from a password or file.
    """
    if os.path.exists(KEY_FILE):
        # Read the key from the file
        with open(KEY_FILE, 'rb') as f:
            key = f.read()
    else:
        # Generate a new key
        print(f"No key file found. Generating a new key in {KEY_FILE}...")
        # AES-256 uses a 32-byte key
        key = AESGCM.generate_key(bit_length=256)
        with open(KEY_FILE, 'wb') as f:
            f.write(key)
        print("New key generated and saved.")
    
    return key

# Load the key when the module is imported
AES_KEY = get_key()

def encrypt_message(message: str) -> bytes:
    """
    Encrypts a string message using AES-GCM.
    Returns bytes in the format: nonce + ciphertext + tag
    """
    try:
        aesgcm = AESGCM(AES_KEY)
        # Nonce (Number used once) must be unique for each encryption
        nonce = os.urandom(12)  # 96 bits is recommended
        
        # Convert message to bytes
        plaintext_bytes = message.encode('utf-8')
        
        # Encrypt
        ciphertext = aesgcm.encrypt(nonce, plaintext_bytes, None)
        
        # Return nonce concatenated with ciphertext (which includes the tag)
        return nonce + ciphertext
    except Exception as e:
        print(f"Encryption error: {e}")
        return b""

def decrypt_message(encrypted_message: bytes) -> str:
    """
    Decrypts a message using AES-GCM.
    Expects bytes in the format: nonce + ciphertext + tag
    """
    try:
        aesgcm = AESGCM(AES_KEY)
        
        # Split the nonce from the ciphertext
        nonce = encrypted_message[:12]
        ciphertext = encrypted_message[12:]
        
        # Decrypt
        plaintext_bytes = aesgcm.decrypt(nonce, ciphertext, None)
        
        # Convert back to string
        return plaintext_bytes.decode('utf-8')
    except Exception as e:
        # This is CRITICAL. If decryption fails (bad key, corrupt data, attack)
        # it will raise an exception. We return None to signal failure.
        # print(f"Decryption error: {e}")
        return None

