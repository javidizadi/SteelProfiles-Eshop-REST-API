from datetime import datetime
from typing import Annotated

from pydantic import BaseModel, Field


class ProfilSpecsByLengthBase(BaseModel):
    thickness_mm: float | None = None
    length_cm: float | None = None
    width_cm: float | None = None
    linear_density_kg_m: float | None = None


class ProfilSpecsByLengthCreate(ProfilSpecsByLengthBase):
    thickness_mm: Annotated[float, Field(ge=0)]
    length_cm: Annotated[float, Field(ge=0)]
    width_cm: Annotated[float, Field(ge=0)]
    linear_density_kg_m: Annotated[float, Field(ge=0)]


class ProfilSpecsByLengthUpdate(ProfilSpecsByLengthBase):
    thickness_mm: Annotated[float | None, Field(ge=0)] = None
    length_cm: Annotated[float | None, Field(ge=0)] = None
    width_cm: Annotated[float | None, Field(ge=0)] = None
    linear_density_kg_m: Annotated[float | None, Field(ge=0)] = None


class ProfilSpecsByLengthInDBBase(ProfilSpecsByLengthBase):
    id: int
    product_id: int | None
    thickness_mm: float
    length_cm: float
    width_cm: float
    linear_density_kg_m: float

    class Config:
        from_attributes = True


class ProfilSpecsByLengthInDB(ProfilSpecsByLengthInDBBase):
    created_at: datetime
    updated_at: datetime


class ProfilSpecsByLength(ProfilSpecsByLengthInDBBase):
    pass
