from typing import List

from sqlalchemy import Boolean, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base_class import Base
from models.product import Product


class SubCategory(Base):
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    category_id: Mapped[int] = mapped_column(
        ForeignKey("category.id"), nullable=False
    )
    is_active: Mapped[bool] = mapped_column(Boolean, server_default="true")

    products: Mapped[List["Product"]] = relationship(
        back_populates="subcategory_id"
    )
