from datetime import datetime
from typing import Annotated

from pydantic import BaseModel, Field


class ProductBase(BaseModel):
    description: str | None = None
    price_rial: float | None = None


class ProductCreate(ProductBase):
    description: Annotated[str | None, Field(max_length=600)] = None
    price_rial: Annotated[float | None, Field(ge=0)] = None


class ProductUpdate(ProductBase):
    description: Annotated[str | None, Field(max_length=600)] = None
    price_rial: Annotated[float | None, Field(ge=0)] = None


class ProductInDBBase(ProductBase):
    id: int
    sub_category_id: int | None
    provider_id: int | None

    class Config:
        from_attributes = True


class ProductInDB(ProductInDBBase):
    created_at: datetime
    updated_at: datetime


class Product(ProductInDBBase):
    pass
