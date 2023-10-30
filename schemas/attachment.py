from datetime import datetime
from uuid import UUID
from pydantic import BaseModel, Field, PositiveInt
from typing import Annotated


class AttachmentBase(BaseModel):
    file_name: Annotated[str, Field(max_length=200)]
    file_id: UUID


class Config:
    orm_mode = True


class AttachmentCreate(AttachmentBase):
    pass


class Attachment(AttachmentBase):
    id: PositiveInt
    created_at: datetime
