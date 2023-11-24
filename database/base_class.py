from datetime import datetime
from typing import Any

from sqlalchemy import DateTime, func
from sqlalchemy.ext.asyncio import AsyncAttrs
from sqlalchemy.orm import Mapped, as_declarative, declared_attr, mapped_column


@as_declarative()
class Base(AsyncAttrs):
    id: Any
    __name__: str

    @declared_attr  # type: ignore
    def __tablename__(cls) -> str:
        return get_table_name(cls)


class TimeAttr:
    created_at: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now(), onupdate=func.now()
    )


def get_table_name(cls) -> str:
    cls_name = cls.__name__
    tbl_name = str()
    tbl_name += cls_name[0].lower()

    for i in range(1, len(cls_name)):
        if cls_name[i].isupper():
            tbl_name += "_"

        tbl_name += cls_name[i].lower()

    return tbl_name
