from datetime import datetime
from pydantic import EmailStr, BaseModel, Field, PositiveInt
from typing import Annotated, List

from models.user import Roles
from .custom_order import CustomOrder
from .shipment_address import ShipmentAddress
from .order import Order


class UserBase(BaseModel):
    phone: Annotated[str, Field(pattern=r"^09\d{9}$")]

    class Config:
        orm_mode = True


class UserCreate(UserBase):
    password: Annotated[str, Field(
        pattern=r"^(?=.*[A-Z].*[A-Z])(?=.*[!@#$&*])\(?=.*[0-9].*[0-9])(?=.*[a-z].*[a-z].*[a-z]).{8}$")]


class UserLogin(UserBase):
    password: str


class User(UserBase):
    id: PositiveInt
    email: Annotated[EmailStr | None, Field(max_length=100)] = None
    first_name: Annotated[str, Field(max_length=100)]
    last_name: Annotated[str, Field(max_length=100)]
    is_active: bool
    is_deleted: bool
    orders: List[Order]
    custom_orders: List[CustomOrder]
    addresses = List[ShipmentAddress]
    created_at: datetime
    updated_at: datetime
    token_sub: str
    role: Roles
