from sqlalchemy import Column, Float, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from database.db import TableBase


class Product(TableBase):
    __tablename__ = 'products'
    id = Column(Integer, nullable=False, primary_key=True, index=True)
    description = Column(String(600), nullable=True)
    price_rial = Column(Float(precision=3))
    category_id = Column(Integer, ForeignKey('categories.id'), nullable=False)
    provider_id = Column(Integer, ForeignKey('providers.id'), nullable=False)

    category = relationship("Category", back_populates="products")
    provider = relationship("Provider", back_populates="products")
