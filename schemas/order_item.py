from datetime import datetime
from typing import Annotated

from pydantic import BaseModel, Field


class OrderItemBase(BaseModel):
    by_length: bool | None = None
    length_m: float | None = None
    quantity: int | None = None
    price_rial: float | None = None


class OrderItemCreate(OrderItemBase):
    by_length: Annotated[bool, Field()] = False
    length_m: Annotated[float | None, Field(ge=0)] = None
    quantity: Annotated[int | None, Field(ge=0)] = None
    price_rial: Annotated[float, Field(ge=0)]


class OrderItemUpdate(OrderItemCreate):
    by_length: Annotated[bool | None, Field()] = None
    price_rial: Annotated[float | None, Field(ge=0)] = None


class OrderItemInDBBase(OrderItemBase):
    id: int
    order_id: int
    product_id: int | None
    by_length: bool
    price_rial: float

    class Config:
        from_attributes = True


class OrderItemInDB(OrderItemInDBBase):
    created_at: datetime
    updated_at: datetime


class OrderItem(OrderItemInDBBase):
    pass
