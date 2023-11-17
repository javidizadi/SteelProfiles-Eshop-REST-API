from datetime import datetime
from typing import Annotated

from pydantic import BaseModel, Field


class ShipmentAddressBase(BaseModel):
    name: str | None = None
    phone: str | None = None
    address: str | None = None


class ShipmentAddressCreate(ShipmentAddressBase):
    name: Annotated[str, Field(max_length=50)]
    phone: Annotated[str | None, Field(max_length=20)] = None
    address: Annotated[str, Field(max_length=1000)]


class ShipmentAddressUpdate(ShipmentAddressBase):
    name: Annotated[str | None, Field(max_length=50)] = None
    phone: Annotated[str | None, Field(max_length=20)] = None
    address: Annotated[str | None, Field(max_length=1000)] = None


class ShipmentAddressInDBBase(ShipmentAddressBase):
    id: int
    user_id: int
    name: str
    address: str

    class Config:
        from_attributes = True


class ShipmentAddressInDB(ShipmentAddressInDBBase):
    created_at: datetime
    updated_at: datetime


class ShipmentAddress(ShipmentAddressInDBBase):
    pass
