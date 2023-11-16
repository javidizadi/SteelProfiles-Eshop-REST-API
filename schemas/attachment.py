from datetime import datetime
from typing import Annotated, Optional
from uuid import UUID

from pydantic import BaseModel, Field


class AttachmentBase(BaseModel):
    file_name: Optional[str] = None


class AttachmentCreate(AttachmentBase):
    file_name: Annotated[str, Field(max_length=200)]


class AttachmentUpdate(AttachmentBase):
    file_name: Annotated[Optional[str], Field(max_length=200)] = None


class AttachmentInDBBase(AttachmentBase):
    id: int
    file_id: UUID

    class Config:
        from_attributes = True


class AttachmentInDB(AttachmentInDBBase):
    created_at: datetime


class Attachment(AttachmentInDBBase):
    pass
