from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from database.db import TableBase


class SubCategory(TableBase):
    __tablename__ = 'sub_categories'
    id = Column(Integer, nullable=False, primary_key=True)
    name = Column(String(100), nullable=False)
    category_id = Column(Integer, ForeignKey('categories.id'), nullable=False)

    category = relationship('Category', back_populates='sub_categories')
