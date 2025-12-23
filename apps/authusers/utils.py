import secrets
import hashlib

def generate_otp():
    code = f"{secrets.randbelow(10**6):06}"
    hashed = hashlib.sha256(code.encode()).hexdigest()
    return code, hashed
