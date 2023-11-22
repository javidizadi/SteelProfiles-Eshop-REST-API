from datetime import datetime
from typing import Annotated

from pydantic import BaseModel, Field

from models.order import Order_Status


class OrderBase(BaseModel):
    description: str | None = None
    total_price_rial: float | None = None
    order_status: Order_Status | None = None


class OrderCreate(OrderBase):
    description: Annotated[str | None, Field(max_length=1023)] = None
    total_price_rial: Annotated[float | None, Field(ge=0)] = None
    order_status: Annotated[Order_Status, Field()] = Order_Status.Pending


class OrderUpdate(OrderBase):
    description: Annotated[str | None, Field(max_length=1023)] = None
    total_price_rial: Annotated[float | None, Field(ge=0)] = None
    order_status: Annotated[Order_Status | None, Field()] = None


class OrderInDBBase(OrderBase):
    id: int
    user_id: int
    address_id: int | None
    order_status: Order_Status

    class Config:
        from_attributes = True


class OrderInDB(OrderInDBBase):
    created_at: datetime
    updated_at: datetime


class Order(OrderInDBBase):
    pass
