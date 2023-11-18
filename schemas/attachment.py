from datetime import datetime
from typing import Annotated, Optional

from pydantic import BaseModel, Field


class AttachmentBase(BaseModel):
    file_name: Optional[str] = None


class AttachmentCreate(AttachmentBase):
    file_name: Annotated[str, Field(max_length=200)]
    file_id: str


class AttachmentUpdate(AttachmentBase):
    file_name: Annotated[Optional[str], Field(max_length=200)] = None


class CustomOrderAttachmentInDBBase(AttachmentBase):
    id: int
    custom_order_id: int

    class Config:
        from_attributes = True


class CustomOrderAttachmentInDB(CustomOrderAttachmentInDBBase):
    file_id: str
    created_at: datetime
    updated_at: datetime


class CustomOrderAttachment(CustomOrderAttachmentInDBBase):
    pass
