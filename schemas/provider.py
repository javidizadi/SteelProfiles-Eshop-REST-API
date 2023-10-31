from typing import Annotated
from pydantic import BaseModel, Field, PositiveInt


class ProviderBase(BaseModel):
    name: Annotated[str, Field(max_length=100, min_length=3)]


class Provider(ProviderBase):
    id: PositiveInt


class ProviderCreate(ProviderBase):
    pass
