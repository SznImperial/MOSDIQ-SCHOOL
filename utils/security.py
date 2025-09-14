# utils/security.py
from passlib.hash import bcrypt
import random, string
from datetime import datetime

def hash_password(password: str) -> str:
    return bcrypt.hash(password)

def verify_password(plain: str, hashed: str) -> bool:
    return bcrypt.verify(plain, hashed)

def gen_order_id(prefix: str = "ORD", digits: int = 8) -> str:
    return f"{prefix}{''.join(random.choices(string.digits, k=digits))}"

def now_iso():
    return datetime.utcnow().isoformat()
