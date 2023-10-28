from sqlalchemy import Column, Integer, String, DateTime, Boolean, Enum, func
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID

import enum

from database.db import TableBase


class Roles(enum.Enum):
    User = 'user'
    BlogWriter = 'blog_writer'
    Admin = 'admin'
    SuperUser = 'super_user'


class User(TableBase):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, nullable=False, index=True)
    phone = Column(String(20), unique=True, nullable=False, index=True)
    email = Column(String(100), nullable=True)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=False, server_default=func.now())
    hashed_password = Column(String(97), nullable=False)
    token_sub = Column(UUID(as_uuid=False), nullable=False,
                       server_default=func.gen_random_uuid())
    is_active = Column(Boolean, nullable=False, server_default='true')
    is_deleted = Column(Boolean, nullable=False, server_default='false')
    role = Column(Enum(Roles), nullable=False,
                  server_default='User')

    orders = relationship("Order")
    custom_orders = relationship("CustomOrder")
    addresses = relationship("ShipmentAddress")
