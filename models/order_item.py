from database.db import TableBase
from sqlalchemy import NUMERIC, Boolean, Column, ForeignKey, Integer


class OrderItem(TableBase):
    __tablename__ = 'order_items'
    id = Column(Integer, nullable=False, primary_key=True)
    order_id = Column(Integer, ForeignKey('orders.id'))
    product_id = Column(Integer, ForeignKey('products.id'), nullable=False)
    by_length = Column(Boolean, server_default='false', nullable=False)
    length_m = Column(NUMERIC(6, 2), nullable=True)
    quantity = Column(Integer, nullable=True)
    price_rial = Column(NUMERIC(10, 2), nullable=False)
