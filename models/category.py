from typing import List

from sqlalchemy import Boolean, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base_class import Base
from models.sub_category import SubCategory


class Category(Base):
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    is_active: Mapped[str] = mapped_column(Boolean, server_default="true")

    sub_categories: Mapped[List["SubCategory"]] = relationship(
        back_populates="category_id", cascade="all, delete-orphan"
    )
