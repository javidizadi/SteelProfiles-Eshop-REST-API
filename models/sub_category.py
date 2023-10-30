from sqlalchemy import Boolean, Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from database.db import TableBase


class SubCategory(TableBase):
    __tablename__ = 'sub_categories'
    id = Column(Integer, nullable=False, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    category_id = Column(Integer, ForeignKey('categories.id'), nullable=False)
    is_active = Column(Boolean, nullable=False, server_default='true')

    products = relationship('Product')
