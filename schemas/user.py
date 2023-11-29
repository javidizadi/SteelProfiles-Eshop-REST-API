from datetime import datetime
from re import compile
from typing import Annotated, Optional

from pydantic import BaseModel, EmailStr, Field, field_validator

STRONG_PASSWORD_REGEX = compile(
    r"^(?=.*[A-Z])"  # At least one uppercase letters
    r"(?=.*[!@#$&*])"  # At least one special character
    r"(?=.*[0-9].*[0-9])"  # At least two digits
    r"(?=.*[a-z].*[a-z].*[a-z])"  # At least three lowercase letters
    r".{8}"  # At least eight total characters
)

PHONE_REGEX = r"^09\d{9}$"


class UserBase(BaseModel):
    phone: Optional[str] = None
    email: Optional[str] = None
    full_name: Optional[str] = None


class UserCreate(UserBase):
    password: str
    phone: Annotated[str, Field(pattern=PHONE_REGEX)]
    email: Annotated[Optional[EmailStr], Field(max_length=100)] = None
    full_name: Annotated[str, Field(max_length=200)]

    @field_validator("password")
    @classmethod
    def check_password_strong(cls, v: str) -> str:
        if STRONG_PASSWORD_REGEX.match(v) is None:
            raise ValueError("Your password isn't strong enough.")
        return v


class UserUpdate(UserCreate):
    password: Optional[str] = None
    phone: Annotated[Optional[str], Field(pattern=PHONE_REGEX)] = None
    email: Annotated[Optional[EmailStr], Field(max_length=100)] = None
    full_name: Annotated[Optional[str], Field(max_length=200)] = None


class UserInDBBase(UserBase):
    id: Optional[int] = None

    class Config:
        from_attributes = True


class User(UserInDBBase):
    is_superuser: bool
    is_active: bool


class UserInDB(UserInDBBase):
    hashed_password: str
    created_at: datetime
    updated_at: datetime
    is_active: bool = False
    is_deleted: bool = False
    is_superuser: bool = False
