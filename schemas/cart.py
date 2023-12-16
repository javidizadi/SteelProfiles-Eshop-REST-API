from datetime import datetime
from typing import Annotated, Any, List

from pydantic import BaseModel, Field


class CartItem(BaseModel):
    category_id: int
    product_id: int
    amount: float


class CartItemCreate(BaseModel):
    product_id: Annotated[int, Field(ge=0)]
    amount: Annotated[float, Field(gt=0)]


class CartItemUpdate(BaseModel):
    amount: Annotated[float, Field(gt=0)]


class Cart(BaseModel):
    items: List[CartItem]


class CartInDB(Cart):
    user_id: Any
    updated_at: datetime


class CartCreate(BaseModel):
    user_id: Annotated[int, Field(ge=0)]
    updated_at: datetime
    items: List[CartItem]
