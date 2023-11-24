from typing import TYPE_CHECKING, Optional

from sqlalchemy import NUMERIC, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base_class import Base, TimeAttr

if TYPE_CHECKING:
    from .provider import Provider
    from .sub_category import SubCategory


class Product(Base, TimeAttr):
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    description: Mapped[Optional[str]] = mapped_column(String(600))
    price_rial: Mapped[Optional[float]] = mapped_column(NUMERIC(20, 2))
    sub_category_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("sub_category.id", ondelete="SET NULL"),
        nullable=True,
    )
    provider_id: Mapped[Optional[int]] = mapped_column(
        Integer, ForeignKey("provider.id", ondelete="SET NULL"), nullable=True
    )

    provider: Mapped["Provider"] = relationship(back_populates="products")
    subcategory: Mapped["SubCategory"] = relationship(
        back_populates="products"
    )
