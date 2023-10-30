from typing import Annotated
from pydantic import BaseModel, Field, PositiveInt


class ProfileSpecificationBase(BaseModel):
    product_id: PositiveInt
    thickness_mm: Annotated[float, Field(ge=0)]
    length_cm: Annotated[float, Field(ge=0)]
    width_cm: Annotated[float, Field(ge=0)]
    branch_length_m: Annotated[float, Field(ge=0)]
    branch_mass_kg: Annotated[float, Field(ge=0)]


class ProfileSpecificationCreate(ProfileSpecificationBase):
    pass


class ProfileSpecificationUpdate(ProfileSpecificationBase):
    pass


class ProfileSpecification(ProfileSpecificationBase):
    id: PositiveInt

    class Config:
        orm_mode = True
