from typing import Optional

from sqlalchemy import NUMERIC, String
from sqlalchemy.orm import Mapped, mapped_column

from database.base_class import Base


class ProfilView:
    __table_args__ = {"info": {"is_view": True}}  # Flag this as a view
    provider: Mapped[str] = mapped_column(String(100), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(String(600))
    thickness_mm: Mapped[float] = mapped_column(NUMERIC(5, 2), nullable=False)
    length_cm: Mapped[float] = mapped_column(NUMERIC(5, 2), nullable=False)
    width_cm: Mapped[float] = mapped_column(NUMERIC(5, 2), nullable=False)


class ProfilByBranchView(Base, ProfilView):
    product_id: Mapped[int] = mapped_column(primary_key=True)
    branch_length_m: Mapped[float] = mapped_column(
        NUMERIC(5, 2), nullable=False
    )
    branch_mass_kg: Mapped[float] = mapped_column(
        NUMERIC(5, 2), nullable=False
    )
    price_by_branch_rial: Mapped[Optional[float]] = mapped_column(
        NUMERIC(20, 2)
    )


class ProfilByLengthView(Base, ProfilView):
    product_id: Mapped[int] = mapped_column(primary_key=True)
    linear_density_kg_m: Mapped[float] = mapped_column(
        NUMERIC(10, 2), nullable=False
    )
    price_by_one_kg_rial: Mapped[Optional[float]] = mapped_column(
        NUMERIC(20, 2)
    )
