from sqlalchemy import Column, ForeignKey, Integer, String
from database.db import TableBase


class SubCategory(TableBase):
    __tablename__ = 'sub_categories'
    id = Column(Integer, nullable=False, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    category_id = Column(Integer, ForeignKey('categories.id'), nullable=False)
