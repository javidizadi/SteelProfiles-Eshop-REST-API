from secrets import choice
from string import digits

from pydantic import RedisDsn
from redis import asyncio as aioredis

from core.config import settings

OTP_LENGTH = 6
_DEFAULT_OTP_EXPIRE_PERIOD_SEC = 300


class OTPDBService:
    def __init__(self, redis_url: RedisDsn) -> None:
        self._url = redis_url.__str__()

    def connect(self) -> None:
        self._client = aioredis.from_url(
            url=self._url,
            decode_responses=True,
        )

    async def close(self) -> None:
        await self._client.aclose()

    async def generate_otp(
        self, key: str, expire_period_sec: int | None = None
    ) -> str:
        if expire_period_sec is None:
            expire_period_sec = _DEFAULT_OTP_EXPIRE_PERIOD_SEC
        otp = "".join(choice(digits) for _ in range(OTP_LENGTH))
        await self._client.setex(name=key, time=expire_period_sec, value=otp)
        return otp

    async def verify_otp(self, key: str, otp: str) -> bool:
        code = await self._client.get(key)
        if code and otp == code:
            await self._client.delete(key)
            return True
        return False

    async def otp_exists(self, key: str) -> bool:
        count = await self._client.exists(key)
        return count == 1


otp_db_service = OTPDBService(settings.REDIS_OTP_URL)
