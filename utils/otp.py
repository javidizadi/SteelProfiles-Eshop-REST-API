from secrets import choice
from string import digits

from decouple import config
from redis import asyncio as aioredis

_REDIS_HOST = str(config("REDIS_HOST"))
_REDIS_PORT = int(config("REDIS_PORT"))
_REDIS_OTP_DB_NUM = int(config("REDIS_OTP_DB_NUM"))

OTP_LENGTH = 6
_DEFAULT_OTP_EXPIRE_PERIOD_SEC = 300


_client = aioredis.StrictRedis(
    host=_REDIS_HOST,
    port=_REDIS_PORT,
    db=_REDIS_OTP_DB_NUM,
    decode_responses=True,
)


async def generate_otp(key: str, expire_period_sec: int | None = None) -> str:
    if expire_period_sec is None:
        expire_period_sec = _DEFAULT_OTP_EXPIRE_PERIOD_SEC
    otp = "".join(choice(digits) for _ in range(OTP_LENGTH))
    await _client.setex(name=key, time=expire_period_sec, value=otp)
    return otp


async def verify_otp(key: str, otp: str) -> bool:
    code = await _client.get(key)
    if code and otp == code:
        await _client.delete(key)
        return True
    return False


async def otp_exists(key: str) -> bool:
    count = await _client.exists(key)
    return count == 1
