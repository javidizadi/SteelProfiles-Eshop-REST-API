from sqlalchemy import Column, NUMERIC, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from database.db import TableBase


class Product(TableBase):
    __tablename__ = 'products'
    id = Column(Integer, nullable=False, primary_key=True, index=True)
    description = Column(String(600), nullable=True)
    price_rial = Column(NUMERIC(10, 2))
    sub_category_id = Column(Integer, ForeignKey(
        'sub_categories.id'), nullable=False)
    provider_id = Column(Integer, ForeignKey('providers.id'), nullable=False)

    sub_category = relationship("SubCategory", back_populates="products")
    provider = relationship("Provider", back_populates="products")
