# crypto_util.py
from cryptography.fernet import Fernet
import os

KEY_FILE = "fernet.key"

def generate_key():
    key = Fernet.generate_key()
    with open(KEY_FILE, "wb") as f:
        f.write(key)
    return key

def load_key():
    if os.path.exists(KEY_FILE):
        with open(KEY_FILE, "rb") as f:
            return f.read()
    else:
        return generate_key()

def get_cipher():
    key = load_key()
    return Fernet(key)

if __name__ == "__main__":
    k = generate_key()
    print("Key generated and saved to", KEY_FILE)
