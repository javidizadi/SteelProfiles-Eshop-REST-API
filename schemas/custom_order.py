from datetime import datetime
from typing import Annotated, Optional

from pydantic import BaseModel, Field

from models.order import Order_Status


class CustomOrderBase(BaseModel):
    description: Optional[str] = None
    order_status: Optional[Order_Status] = None
    price_rial: Optional[float] = None


class CustomOrderCreate(CustomOrderBase):
    price_rial: Annotated[float, Field(ge=0)]


class CustomOrderUpdate(CustomOrderBase):
    price_rial: Annotated[Optional[float], Field(ge=0)]


class CustomOrderInDBBase(CustomOrderBase):
    id: int

    class Config:
        from_attributes = True


class CustomOrderInDB(CustomOrderInDBBase):
    created_at: datetime
    updated_at: datetime


class CustomOrder(CustomOrderInDBBase):
    pass
