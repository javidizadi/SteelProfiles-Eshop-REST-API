from typing import TYPE_CHECKING, List

from sqlalchemy import Boolean, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base_class import Base, TimeAttr

if TYPE_CHECKING:
    from .category import Category
    from .product import Product


class SubCategory(Base, TimeAttr):
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    category_id: Mapped[int] = mapped_column(
        ForeignKey("category.id", ondelete="SET NULL"), nullable=True
    )
    is_active: Mapped[bool] = mapped_column(Boolean, server_default="true")

    category: Mapped["Category"] = relationship(
        back_populates="sub_categories"
    )
    products: Mapped[List["Product"]] = relationship(
        back_populates="subcategory"
    )
