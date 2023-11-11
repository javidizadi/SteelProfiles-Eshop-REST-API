from datetime import datetime
from re import compile
from typing import Annotated, Optional

from pydantic import (
    BaseModel,
    EmailStr,
    Field,
    ValidationError,
    field_validator,
)

STRONG_PASSWORD_REGEX = compile(
    r"^(?=.*[A-Z].*[A-Z])"  # At least two uppercase letters
    r"(?=.*[!@#$&*])"  # At least one special character
    r"(?=.*[0-9].*[0-9])"  # At least two digits
    r"(?=.*[a-z].*[a-z].*[a-z])"  # At least three lowercase letters
    r".{8}$"  # At least eight total characters
)


class UserBase(BaseModel):
    phone: Optional[str] = None
    email: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    is_active: bool = True
    is_superuser: bool = False


class UserCreate(UserBase):
    password: str
    phone: Annotated[str, Field(pattern=r"^09\d{9}$")]
    email: Annotated[Optional[EmailStr], Field(max_length=100)] = None
    first_name: Annotated[str, Field(max_length=100)]
    last_name: Annotated[str, Field(max_length=100)]

    @field_validator("password")
    @classmethod
    def check_password_strong(cls, v: str) -> str:
        if STRONG_PASSWORD_REGEX.match(v) is None:
            raise ValidationError("Your password isn't strong enough.")
        return v


class UserUpdate(UserBase):
    password: Optional[str] = None
    phone: Annotated[Optional[str], Field(pattern=r"^09\d{9}$")] = None
    email: Annotated[Optional[EmailStr], Field(max_length=100)] = None
    first_name: Annotated[Optional[str], Field(max_length=100)] = None
    last_name: Annotated[Optional[str], Field(max_length=100)] = None

    @field_validator("password")
    @classmethod
    def check_password_strong(cls, v: str) -> str:
        if STRONG_PASSWORD_REGEX.match(v) is None:
            raise ValidationError("Your password isn't strong enough.")
        return v


class UserInDBBase(UserBase):
    id: Optional[int] = None

    class Config:
        orm_mode = True


class User(UserInDBBase):
    pass


class UserInDB(UserInDBBase):
    hashed_password: str
    is_deleted: bool
    created_at: datetime
    updated_at: datetime
