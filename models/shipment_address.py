from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, func
from database.db import TableBase


class ShipmentAddress(TableBase):
    __tablename__ = 'shipment_addresses'

    id = Column(Integer, nullable=False, primary_key=True)
    name = Column(String(50), nullable=False)
    user_id = Column(Integer, ForeignKey('users.id'), index=True)
    phone = Column(String(20), nullable=True)
    address = Column(String(1000), nullable=False)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=False, server_default=func.now())
