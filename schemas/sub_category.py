from typing import Annotated, Optional

from pydantic import BaseModel, Field


class SubCategoryBase(BaseModel):
    name: Optional[str] = None
    is_active: bool = True


class SubCategoryCreate(SubCategoryBase):
    name: Annotated[str, Field(max_length=100)]


class SubCategoryUpdate(SubCategoryBase):
    name: Annotated[Optional[str], Field(max_length=100)] = None


class SubCategoryInDBBase(SubCategoryBase):
    id: int
    category_id: int | None

    class Config:
        from_attributes = True


class SubCategoryInDB(SubCategoryInDBBase):
    pass


class SubCategory(SubCategoryInDBBase):
    pass
