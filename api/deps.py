from typing import AsyncGenerator

from fastapi import Depends, Header, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from pydantic import ValidationError
from sqlalchemy.ext.asyncio import AsyncSession

import crud
import models
import schemas
from core.config import settings
from core.security import ALGORITHM
from database.session import AsyncSessionLocal

MAX_UPLOAD_SIZE_MB = settings.MAX_UPLOAD_SIZE_MB
_JWT_SECRET = settings.JWT_SECRET.get_secret_value()

reusable_oauth2 = OAuth2PasswordBearer(
    tokenUrl=f"/{settings.API_VERSION}/login/access-token"
)


async def get_db() -> AsyncGenerator:
    async with AsyncSessionLocal() as db:
        try:
            yield db
        finally:
            pass


async def get_current_user(
    db: AsyncSession = Depends(get_db), token: str = Depends(reusable_oauth2)
) -> models.User:
    try:
        payload = jwt.decode(
            token=token, key=_JWT_SECRET, algorithms=[ALGORITHM]
        )
        token_data = schemas.TokenPayload(**payload)
    except (JWTError, ValidationError):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Credentials are not valid.",
        )
    user = await crud.user.get(db, id=token_data.sub)
    if user is None or user.is_deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not found."
        )
    return user


async def get_current_active_user(
    user: models.User = Depends(get_current_user),
) -> models.User:
    if not crud.user.is_active(user):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, detail="Inactive user."
        )
    return user


async def get_current_active_superuser(
    user: models.User = Depends(get_current_active_user),
) -> models.User:
    if not crud.user.is_superuser(user):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You don't have enough permissions.",
        )
    return user


async def valid_content_length(
    content_length: int = Header(..., lt=MAX_UPLOAD_SIZE_MB * (10**6))
):
    return content_length
