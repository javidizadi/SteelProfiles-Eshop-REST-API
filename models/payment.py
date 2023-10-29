from sqlalchemy import NUMERIC, Column, DateTime, Enum, ForeignKey, Integer, String, func
from sqlalchemy.dialects.postgresql import UUID
from enum import Enum as EnumBase
from database.db import TableBase


class Payment_Status(EnumBase):
    Pending = 'pending'
    Done = 'done'
    Error = 'error'


class Payment(TableBase):
    __tablename__ = 'payments'
    id = Column(Integer, nullable=False, primary_key=True)
    order_id = Column(Integer, ForeignKey('orders.id'), nullable=False)
    authority_id = Column(UUID(as_uuid=False), nullable=False)
    amount_toman = Column(NUMERIC(20, 2), nullable=False)
    ref_id = Column(String(64), nullable=True)
    status_code = Column(Integer, nullable=False)
    payment_status = Column(Enum(Payment_Status),
                            nullable=False, server_default='Pending')
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=False, server_default=func.now())
