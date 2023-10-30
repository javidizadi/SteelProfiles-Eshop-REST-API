from typing import Annotated, List
from pydantic import BaseModel, Field, PositiveInt

from .product import Product


class SubCategoryBase(BaseModel):
    name: Annotated[str, Field(max_length=100)]
    category_id: PositiveInt
    is_active: bool
    products: List[Product]


class SubCategoryCreate(SubCategoryBase):
    pass


class SubCategoryUpdate(SubCategoryBase):
    pass


class SubCategory(SubCategoryBase):
    id: PositiveInt

    class Config:
        orm_mode = True
