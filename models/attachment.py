from sqlalchemy import Column, Integer, String
from sqlalchemy.dialects.postgresql import UUID
from database.db import TableBase


class Attachment(TableBase):
    __tablename__ = 'attachments'
    id = Column(Integer, nullable=False, primary_key=True)
    file_name = Column(String(200), nullable=False)
    file_id = Column(UUID, nullable=False)
