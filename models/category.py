from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import relationship
from database.db import TableBase


class Category(TableBase):
    __tablename__ = 'categories'
    id = Column(Integer, nullable=False, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    is_active = Column(Boolean, nullable=False, server_default='true')

    sub_categories = relationship("SubCategorie")
