from hashlib import scrypt
from secrets import token_bytes
from hmac import compare_digest
from dataclasses import dataclass
from app.user_access import Principal

def password_hash(password):
    if not 12<=len(password)<=256: raise ValueError("Invalid password length")
    salt=token_bytes(16)
    return salt.hex()+":"+scrypt(password.encode(),salt=salt,n=16384,r=8,p=1).hex()

def verify_password(password, encoded):
    if not 12<=len(password)<=256: return False
    try:
        salt,digest=encoded.split(":")
        return compare_digest(scrypt(password.encode(),salt=bytes.fromhex(salt),n=16384,r=8,p=1).hex(),digest)
    except (ValueError,TypeError): return False

@dataclass(frozen=True)
class Account:
    principal: Principal
    password_digest: str

def authenticate(account, password):
    if account is None or not verify_password(password,account.password_digest) or not account.principal.active: return None
    return account.principal
