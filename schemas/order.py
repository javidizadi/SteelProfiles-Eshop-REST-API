from pydantic import BaseModel, Field, PositiveInt
from enum import Enum
from datetime import datetime
from typing import Annotated, List

from .order_item import OrderItem
from .payment import Payment


class OrderStatusEnum(str, Enum):
    Delivered = 'delivered'
    Pending = 'pending'
    Canceled = 'canceled'


class OrderBase(BaseModel):
    user_id: PositiveInt
    description: Annotated[str | None, Field(max_length=1023)] = None
    total_price_rial: float | None = None
    order_status: OrderStatusEnum
    order_items: List[OrderItem]
    payments: List[Payment]


class OrderCreate(OrderBase):
    pass


class OrderUpdate(OrderBase):
    pass


class Order(OrderBase):
    id: PositiveInt
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True
