from datetime import datetime, timedelta
from typing import Any, Union

from jose.jwt import encode
from passlib.context import CryptContext

from core.config import settings

pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")
ALGORITHM = "HS256"


def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(plain_password: str, password_hash: str) -> bool:
    return pwd_context.verify(plain_password, password_hash)


def create_jwt(sub: Union[str, Any], expire_delta: timedelta | None = None):
    if expire_delta is None:
        expire_delta = timedelta(minutes=settings.DEFAULT_JWT_EXP_MIN)

    claims = {"sub": str(sub), "exp": datetime.utcnow() + expire_delta}
    return encode(
        claims=claims,
        key=settings.JWT_SECRET.get_secret_value(),
        algorithm=ALGORITHM,
    )
