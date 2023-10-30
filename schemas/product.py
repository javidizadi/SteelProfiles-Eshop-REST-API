from pydantic import BaseModel, Field, PositiveInt
from typing import Annotated


class ProductBase(BaseModel):
    description: Annotated[str | None, Field(max_length=600)] = None
    price_rial: Annotated[float | None, Field(ge=0)] = None
    sub_category_id: PositiveInt
    provider_id: PositiveInt


class ProductCreate(ProductBase):
    pass


class ProductUpdate(ProductBase):
    pass


class Product(ProductBase):
    id: PositiveInt

    class Config:
        orm_mode = True
