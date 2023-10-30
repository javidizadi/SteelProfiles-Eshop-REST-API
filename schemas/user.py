from datetime import datetime
from pydantic import EmailStr, BaseModel, Field, PositiveInt
from typing import Annotated

from models.user import Roles


class UserBase(BaseModel):
    phone: str

    class Config:
        orm_mode = True


class UserCreate(UserBase):
    password: Annotated[str, Field(
        pattern=r'^(?=.*[A-Z].*[A-Z])(?=.*[!@#$&*])(?=.*[0-9].*[0-9])(?=.*[a-z].*[a-z].*[a-z]).{8}$')]


class UserLogin(UserBase):
    password: str


class User(UserBase):
    id: PositiveInt
    email: Annotated[EmailStr | None, Field(max_length=100)] = None
    first_name: Annotated[str, Field(max_length=100)]
    last_name: Annotated[str, Field(max_length=100)]
    is_active: bool
    is_deleted: bool
    # orders: list[]
    # custom_orders: list[]
    # addresses = list[]
    created_at: datetime
    updated_at: datetime
    token_sub: str
    role: Roles
