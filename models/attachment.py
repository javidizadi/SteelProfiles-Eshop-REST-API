from sqlalchemy import Column, Integer
from sqlalchemy.dialects.postgresql import UUID
from database.db import TableBase


class Attachment(TableBase):
    __tablename__ = 'attachments'
    id = Column(Integer, nullable=False, primary_key=True)
    name = Column(UUID, nullable=False)
