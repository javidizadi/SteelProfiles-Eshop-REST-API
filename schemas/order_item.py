from datetime import datetime
from typing import Annotated

from pydantic import BaseModel, Field


class OrderItemBase(BaseModel):
    amount: float
    price_rial: float


class OrderItemCreate(OrderItemBase):
    amount: Annotated[float, Field(gt=0)]
    price_rial: Annotated[float, Field(ge=0)]
    order_id: Annotated[int, Field(ge=0)]
    product_id: Annotated[int, Field(ge=0)]


class OrderItemInDBBase(OrderItemBase):
    id: int
    order_id: int
    product_id: int | None

    class Config:
        from_attributes = True


class OrderItemInDB(OrderItemInDBBase):
    created_at: datetime
    updated_at: datetime


class OrderItem(OrderItemInDBBase):
    pass
