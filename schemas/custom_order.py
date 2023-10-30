from pydantic import BaseModel, Field, PositiveInt
from enum import Enum
from datetime import datetime
from typing import Annotated, List
from .custom_order_item import CustomOrderItem


class CustomOrderStatusEnum(str, Enum):
    Delivered = 'delivered'
    Pending = 'pending'
    Canceled = 'canceled'


class CustomOrderBase(BaseModel):
    user_id: PositiveInt
    description: str | None = None
    order_status: CustomOrderStatusEnum
    price_rial: Annotated[float, Field(ge=0)]
    order_items = List[CustomOrderItem]


class CustomOrderCreate(CustomOrderBase):
    pass


class CustomOrderUpdate(CustomOrderBase):
    pass


class CustomOrder(CustomOrderBase):
    id: PositiveInt
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True
