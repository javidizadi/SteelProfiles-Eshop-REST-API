from typing import TYPE_CHECKING, Optional

from sqlalchemy import BOOLEAN, NUMERIC, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base_class import Base, TimeAttr

if TYPE_CHECKING:
    from .category import Category
    from .provider import Provider


class Product(Base, TimeAttr):
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    description: Mapped[Optional[str]] = mapped_column(String(600))
    price_rial: Mapped[Optional[float]] = mapped_column(NUMERIC(20, 2))
    category_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("category.id", ondelete="SET NULL"),
        nullable=True,
    )
    provider_id: Mapped[Optional[int]] = mapped_column(
        Integer, ForeignKey("provider.id", ondelete="SET NULL"), nullable=True
    )
    is_active: Mapped[bool] = mapped_column(
        BOOLEAN, server_default="true", nullable=False
    )

    provider: Mapped["Provider"] = relationship(back_populates="products")
    category: Mapped["Category"] = relationship(back_populates="products")
