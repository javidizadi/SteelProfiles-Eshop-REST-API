from datetime import datetime
from enum import Enum
from typing import Annotated

from pydantic import BaseModel, Field


class ProductShapeEnum(str, Enum):
    Rectangle = "Rectangle"
    Circle = "Circle"


class CustomOrderItemBase(BaseModel):
    shape: ProductShapeEnum | None = None
    width_cm: float | None = None
    height_cm: float | None = None
    diameter_cm: float | None = None
    thickness_mm: float | None = None
    quantity: int | None = None
    price_rial: float | None = None


class CustomOrderItemCreate(CustomOrderItemBase):
    shape: Annotated[ProductShapeEnum, Field()]
    width_cm: Annotated[float | None, Field(ge=0)] = None
    height_cm: Annotated[float | None, Field(ge=0)] = None
    diameter_cm: Annotated[float | None, Field(ge=0)] = None
    thickness_mm: Annotated[float, Field(ge=0)]
    quantity: Annotated[int, Field(ge=0)]
    price_rial: Annotated[float | None, Field(ge=0)] = None


class CustomOrderItemUpdate(CustomOrderItemBase):
    shape: Annotated[ProductShapeEnum | None, Field()] = None
    width_cm: Annotated[float | None, Field(ge=0)] = None
    height_cm: Annotated[float | None, Field(ge=0)] = None
    diameter_cm: Annotated[float | None, Field(ge=0)] = None
    thickness_mm: Annotated[float | None, Field(ge=0)] = None
    quantity: Annotated[int | None, Field(ge=0)] = None
    price_rial: Annotated[float | None, Field(ge=0)] = None


class CustomOrderItemInDBBase(CustomOrderItemBase):
    id: int
    custom_order_id: int
    shape: ProductShapeEnum
    thickness_mm: float
    quantity: int

    class Config:
        from_attributes = True


class CustomOrderItemInDB(CustomOrderItemInDBBase):
    created_at: datetime
    updated_at: datetime


class CustomOrderItem(CustomOrderItemInDBBase):
    pass
