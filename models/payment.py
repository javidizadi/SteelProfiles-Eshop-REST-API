from enum import Enum as EnumBase
from typing import TYPE_CHECKING, Optional

from sqlalchemy import CHAR, NUMERIC, Column, Enum, ForeignKey, Table
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base_class import Base, TimeAttr

if TYPE_CHECKING:
    from .user import User


class Payment_Status(EnumBase):
    Pending = "pending"
    Done = "done"
    Unsuccessful = "unsuccessful"


order_payment = Table(
    "order_payment",
    Base.metadata,  # type: ignore
    Column("payment_id", ForeignKey("payment.id")),
    Column("order_id", ForeignKey("order.id")),
)

custom_order_payment = Table(
    "custom_order_payment",
    Base.metadata,  # type: ignore
    Column("payment_id", ForeignKey("payment.id")),
    Column("custom_order_id", ForeignKey("custom_order.id")),
)


class Payment(Base, TimeAttr):
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"))
    ref_id: Mapped[Optional[str]] = mapped_column(CHAR(50), nullable=True)
    shaparak_ref_id: Mapped[Optional[str]] = mapped_column(
        CHAR(20), nullable=True
    )
    amount: Mapped[float] = mapped_column(NUMERIC(30, 2), nullable=False)
    card_num_masked: Mapped[Optional[str]] = mapped_column(
        CHAR(16), nullable=True
    )
    card_num_hash: Mapped[Optional[str]] = mapped_column(
        CHAR(128), nullable=True
    )
    status: Mapped[Payment_Status] = mapped_column(
        Enum(Payment_Status), server_default="Pending", nullable=False
    )

    user: Mapped["User"] = relationship(back_populates="payments")
