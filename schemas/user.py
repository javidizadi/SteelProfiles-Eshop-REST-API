from datetime import datetime
from typing import Annotated, List

from pydantic import BaseModel, EmailStr, Field, PositiveInt

from .custom_order import CustomOrder
from .order import Order
from .shipment_address import ShipmentAddress


class UserBase(BaseModel):
    phone: Annotated[str, Field(pattern=r"^09\d{9}$")]


class UserCreate(UserBase):
    password: Annotated[str, Field()]
    # pattern=r"^(?=.*[A-Z].*[A-Z])(?=.*[!@#$&*])\(?=.*[0-9].*[0-9])(?=.*[a-z].*[a-z].*[a-z]).{8}$")]


class UserLogin(UserBase):
    password: str


class User(UserBase):
    id: PositiveInt
    email: Annotated[EmailStr | None, Field(max_length=100)] = None
    first_name: Annotated[str, Field(max_length=100)]
    last_name: Annotated[str, Field(max_length=100)]
    is_active: bool
    is_deleted: bool
    created_at: datetime
    updated_at: datetime
    token_sub: str
