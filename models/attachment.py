from sqlalchemy import ForeignKey, Integer, String, func
from sqlalchemy.dialects import postgresql
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base_class import Base, TimeAttr
from models.custom_order import CustomOrder


class AttachmentBase:
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    file_name: Mapped[str] = mapped_column(String(200), nullable=False)
    file_id: Mapped[str] = mapped_column(
        postgresql.UUID(as_uuid=False),
        server_default=func.gen_random_uuid(),
        nullable=False,
    )


class CustomOrderAttachment(Base, TimeAttr, AttachmentBase):
    custom_order_id: Mapped[int] = mapped_column(
        ForeignKey("custom_order.id", ondelete="CASCADE"), nullable=False
    )

    custom_order: Mapped["CustomOrder"] = relationship(
        back_populates="attachments"
    )
