from sqlalchemy import NUMERIC, Column, Enum, ForeignKey, Integer
from database.db import TableBase
import enum


class ProductShape(enum.Enum):
    Rectangle = 'rectangle'
    Circle = 'circle'


class CustomOrderItem(TableBase):
    __tablename__ = 'custom_order_items'
    id = Column(Integer, nullable=False, primary_key=True)
    custom_order_id = Column(Integer, ForeignKey('custom_orders.id'))
    shape = Column(Enum(ProductShape), nullable=False)
    width_cm = Column(NUMERIC(10, 2))
    height_cm = Column(NUMERIC(10, 2))
    diameter_cm = Column(NUMERIC(10, 2))
    tickness_mm = Column(NUMERIC(5, 2), nullable=False)
    quantity = Column(Integer, nullable=False)
    price_rial = Column(NUMERIC(20, 2), nullable=True)
