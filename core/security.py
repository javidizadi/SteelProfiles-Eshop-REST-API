from datetime import datetime, timedelta
from typing import Any, Union

from decouple import config
from jose.jwt import encode
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")
_JWT_SECRET = str(config("JWT_SECRET"))
_DEFAULT_JWT_PERIOD_MIN = int(config("DEFAULT_JWT_PERIOD_MIN"))
ALGORITHM = "HS256"


def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(plain_password: str, password_hash: str) -> bool:
    return pwd_context.verify(plain_password, password_hash)


def create_jwt(sub: Union[str, Any], expire_delta: timedelta | None = None):
    if expire_delta is None:
        expire_delta = timedelta(minutes=_DEFAULT_JWT_PERIOD_MIN)

    claims = {"sub": str(sub), "exp": datetime.utcnow() + expire_delta}
    return encode(claims=claims, key=str(_JWT_SECRET), algorithm=ALGORITHM)
