from typing import TYPE_CHECKING, Optional

from sqlalchemy import NUMERIC, Enum, ForeignKey, Integer, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base_class import Base, TimeAttr

from .payment import Payment_Status

if TYPE_CHECKING:
    from .custom_order import CustomOrder


class CustomOrderPayment(Base, TimeAttr):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    custom_order_id: Mapped[int] = mapped_column(
        ForeignKey("custom_order.id", ondelete="CASCADE"), nullable=False
    )
    authority_id: Mapped[str] = mapped_column(
        UUID(as_uuid=False), nullable=False
    )
    amount_toman: Mapped[float] = mapped_column(NUMERIC(20, 2), nullable=False)
    ref_id: Mapped[Optional[str]] = mapped_column(String(64), nullable=True)
    status_code: Mapped[int] = mapped_column(Integer, nullable=False)
    payment_status: Mapped[Payment_Status] = mapped_column(
        Enum(Payment_Status), server_default="Pending"
    )

    custom_order: Mapped["CustomOrder"] = relationship(
        back_populates="payments"
    )
