from typing import Annotated, List
from pydantic import BaseModel, Field, PositiveInt

from .sub_category import SubCategory


class CategoryBase(BaseModel):
    name: Annotated[str, Field(max_length=100)]
    is_active: bool
    sub_categories: List[SubCategory]


class CategoryCreate(CategoryBase):
    pass


class CategoryUpdate(CategoryBase):
    pass


class Category(CategoryBase):
    id: PositiveInt

    class Config:
        orm_mode = True
