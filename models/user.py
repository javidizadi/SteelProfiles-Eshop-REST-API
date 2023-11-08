from sqlalchemy import Boolean, Column, DateTime, Integer, String, func
from sqlalchemy.orm import relationship

from database.base_class import Base


class User(Base):
    id = Column(Integer, primary_key=True, index=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), server_onupdate=func.now())
    full_name = Column(String(200), nullable=False)
    phone = Column(String(20), unique=True, index=True, nullable=False)
    email = Column(String(200), unique=True, index=True)
    hashed_password = Column(String(97), nullable=False)
    is_active = Column(Boolean(), default=False)
    is_deleted = Column(Boolean(), default=False)
    is_superuser = Column(Boolean(), default=False)
    orders = relationship("orders", back_populates="owner")
    custom_orders = relationship("custom_orders", back_populates="owner")
