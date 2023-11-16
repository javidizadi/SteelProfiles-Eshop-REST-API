from typing import Annotated, Optional

from pydantic import BaseModel, Field


class CategoryBase(BaseModel):
    name: Optional[str] = None
    is_active: bool = True


class CategoryCreate(CategoryBase):
    name: Annotated[str, Field(max_length=100)]


class CategoryUpdate(CategoryBase):
    name: Annotated[Optional[str], Field(max_length=100)] = None


class CategoryInDBBase(CategoryBase):
    id: int

    class Config:
        from_attributes = True


class CategoryInDB(CategoryInDBBase):
    pass


class Category(CategoryInDBBase):
    pass
