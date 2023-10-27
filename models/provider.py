from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from database.db import TableBase


class Provider(TableBase):
    __tablename__ = 'providers'
    id = Column(Integer, nullable=False, primary_key=True, index=True)
    name = Column(String(100), nullable=False)

    products = relationship('Product')
