from datetime import datetime
from typing import Annotated

from pydantic import BaseModel, Field


class ProfilSpecsByBranchBase(BaseModel):
    thickness_mm: float | None = None
    length_cm: float | None = None
    width_cm: float | None = None
    branch_length_m: float | None = None
    branch_mass_kg: float | None = None


class ProfilSpecsByBranchCreate(ProfilSpecsByBranchBase):
    thickness_mm: Annotated[float, Field(ge=0)]
    length_cm: Annotated[float, Field(ge=0)]
    width_cm: Annotated[float, Field(ge=0)]
    branch_length_m: Annotated[float, Field(ge=0)]
    branch_mass_kg: Annotated[float, Field(ge=0)]


class ProfilSpecsByBranchUpdate(ProfilSpecsByBranchBase):
    thickness_mm: Annotated[float | None, Field(ge=0)] = None
    length_cm: Annotated[float | None, Field(ge=0)] = None
    width_cm: Annotated[float | None, Field(ge=0)] = None
    branch_length_m: Annotated[float | None, Field(ge=0)] = None
    branch_mass_kg: Annotated[float | None, Field(ge=0)] = None


class ProfilSpecsByBranchInDBBase(ProfilSpecsByBranchBase):
    id: int
    product_id: int | None
    thickness_mm: float
    length_cm: float
    width_cm: float
    branch_length_m: float
    branch_mass_kg: float

    class Config:
        from_attributes = True


class ProfilSpecsByBranchInDB(ProfilSpecsByBranchInDBBase):
    created_at: datetime
    updated_at: datetime


class ProfilSpecsByBranch(ProfilSpecsByBranchInDBBase):
    pass
