from sqlalchemy import Column, DateTime, Integer, String, func
from sqlalchemy.dialects.postgresql import UUID
from database.db import TableBase


class Attachment(TableBase):
    __tablename__ = 'attachments'
    id = Column(Integer, nullable=False, primary_key=True)
    file_name = Column(String(200), nullable=False)
    file_id = Column(UUID, nullable=False)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
