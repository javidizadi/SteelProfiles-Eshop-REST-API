from typing import Annotated
from pydantic import BaseModel, Field, PositiveInt


class SubCategoryBase(BaseModel):
    name: Annotated[str, Field(max_length=100)]
    category_id: PositiveInt
    is_active: bool


class SubCategoryCreate(SubCategoryBase):
    pass


class SubCategoryUpdate(SubCategoryBase):
    pass


class SubCategory(SubCategoryBase):
    id: PositiveInt

    class Config:
        orm_mode = True
