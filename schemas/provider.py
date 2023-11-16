from typing import Annotated, Optional

from pydantic import BaseModel, Field


class ProviderBase(BaseModel):
    name: Optional[str] = None


class ProviderCreate(ProviderBase):
    name: Annotated[str, Field(max_length=100, min_length=3)]


class ProviderUpdate(ProviderBase):
    name: Annotated[Optional[str], Field(max_length=100, min_length=3)] = None


class ProviderInDBBase(ProviderBase):
    id: int

    class Config:
        from_attributes = True


class ProviderInDB(ProviderInDBBase):
    pass


class Provider(ProviderInDBBase):
    pass
