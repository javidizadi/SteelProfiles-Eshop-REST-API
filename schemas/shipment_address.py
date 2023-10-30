from typing import Annotated
from pydantic import BaseModel, Field, PositiveInt
from datetime import datetime


class ShipmentAddressBase(BaseModel):
    name: Annotated[str, Field(max_length=50)]
    user_id: PositiveInt
    phone: Annotated[str | None, Field(max_length=20)] = None
    address: Annotated[str, Field(max_length=1000)]


class ShipmentAddressCreate(ShipmentAddressBase):
    pass


class ShipmentAddressUpdate(ShipmentAddressBase):
    pass


class ShipmentAddress(ShipmentAddressBase):
    id: PositiveInt
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True
