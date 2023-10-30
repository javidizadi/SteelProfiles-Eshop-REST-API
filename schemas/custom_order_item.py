from pydantic import BaseModel, Field, PositiveInt
from enum import Enum
from typing import Annotated


class ProductShapeEnum(str, Enum):
    Rectangle = 'rectangle'
    Circle = 'circle'


class CustomOrderItemBase(BaseModel):
    custom_order_id: PositiveInt
    shape: ProductShapeEnum
    width_cm: Annotated[float | None, Field(ge=0)] = None
    height_cm: Annotated[float | None, Field(ge=0)] = None
    diameter_cm: Annotated[float | None, Field(ge=0)] = None
    thickness_mm: Annotated[float, Field(ge=0)]
    quantity: PositiveInt
    price_rial: Annotated[float | None, Field(ge=0)] = None


class CustomOrderItemCreate(CustomOrderItemBase):
    pass


class CustomOrderItemUpdate(CustomOrderItemBase):
    pass


class CustomOrderItem(CustomOrderItemBase):
    id: PositiveInt

    class Config:
        orm_mode = True
