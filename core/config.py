from enum import Enum
from os import path
from pathlib import Path

from pydantic import AnyHttpUrl, HttpUrl, PostgresDsn, RedisDsn, SecretStr
from pydantic_settings import BaseSettings

PROJECT_ROOT = Path(path.dirname(path.abspath(__file__))).parent.parent


class Settings(BaseSettings):
    PROJECT_NAME: str
    API_VERSION: str
    CORS_ORIGINS: list[str]
    ALEMBIC_DB_URL: PostgresDsn
    SQL_ALCHEMY_DB_URL: PostgresDsn
    REDIS_OTP_URL: RedisDsn
    REDIS_CART_URL: RedisDsn
    S3_STORAGE_ENDPOINT: AnyHttpUrl
    S3_STORAGE_ACCESS_KEY: str
    S3_STORAGE_SECRET_KEY: SecretStr
    S3_ATTACHMENT_BUCKET_NAME: str
    S3_URL_EXP_HOURS: float
    JWT_SECRET: SecretStr
    DEFAULT_JWT_EXP_MIN: float
    MAX_UPLOAD_SIZE_MB: int
    SMS_API_KEY: SecretStr
    SMS_OTP_TEMPLATE_NAME: str
    PAYMENT_GATEWAY_REDIRECT_URL: HttpUrl
    PAYMENT_GATEWAY_MERCHANT_CODE: str
    PAYMENT_GATEWAY_TERMINAL_ID: str
    PAYMENT_GATEWAY_PRIVATE_KEY_FILE_PATH: FilePath

    class CATEGORIES(Enum):
        PROFIL_BY_BRANCH = 1
        PROFIL_BY_LENGTH = 2

    class Config:
        case_sensitive = True


_DB_URL = "**REMOVED**"  # noqa:E501
_REDIS_BASE_URL = (
    "redis://:euXITrr8gtnqZVJlvT7i6ePS@stagingnode.liara.cloud:32948/"
)

settings = Settings(
    PROJECT_NAME="**REMOVED**",
    API_VERSION="v1",
    CORS_ORIGINS=["**REMOVED**"],
    ALEMBIC_DB_URL=PostgresDsn(_DB_URL),
    SQL_ALCHEMY_DB_URL=PostgresDsn(
        _DB_URL.replace("postgresql", "postgresql+asyncpg", 1)
    ),
    REDIS_OTP_URL=RedisDsn(url=_REDIS_BASE_URL + "0"),
    REDIS_CART_URL=RedisDsn(url=_REDIS_BASE_URL + "1"),
    S3_STORAGE_ENDPOINT=AnyHttpUrl(url="**REMOVED**"),
    S3_STORAGE_ACCESS_KEY="**REMOVED**",
    S3_STORAGE_SECRET_KEY=SecretStr(
        secret_value="**REMOVED**"
    ),
    S3_ATTACHMENT_BUCKET_NAME="**REMOVED**",
    S3_URL_EXP_HOURS=2,
    JWT_SECRET=SecretStr(
        secret_value=(
            "**REMOVED**"
        )
    ),
    DEFAULT_JWT_EXP_MIN=500,
    MAX_UPLOAD_SIZE_MB=50,
    SMS_API_KEY=SecretStr(
        secret_value="**REMOVED**"  # noqa:E501
    ),
    SMS_OTP_TEMPLATE_NAME="**REMOVED**",
    PAYMENT_GATEWAY_REDIRECT_URL=HttpUrl(url=""),
    PAYMENT_GATEWAY_TERMINAL_ID="**REMOVED**",
    PAYMENT_GATEWAY_MERCHANT_CODE="**REMOVED**",
    PAYMENT_GATEWAY_PRIVATE_KEY_FILE_PATH=Path(
        path.join(PROJECT_ROOT, "utils", "private_key.xml")
    ),
)
