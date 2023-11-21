from typing import Any, List, Optional

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.sql import select

from crud.base import CRUDBase
from models.order import Order
from schemas.order import OrderCreate, OrderUpdate


class CRUDOrder(CRUDBase[Order, OrderCreate, OrderUpdate]):
    async def create(
        self,
        db: AsyncSession,
        *,
        obj_in: OrderCreate,
        user_id: int,
        address_id: int | None = None
    ) -> Order:
        obj = obj_in.model_dump()
        obj["user_id"] = user_id
        if address_id is not None:
            obj["address_id"] = address_id
        obj_db = Order(**obj)
        db.add(obj_db)
        await db.commit()
        await db.refresh(obj_db)
        return obj_db

    async def get_multi(
        self,
        db: AsyncSession,
        *,
        user_id: Any | None = None,
        skip: int = 0,
        limit: int = 100
    ) -> List[Order]:
        q = select(Order).limit(limit).offset(skip)

        if user_id is not None:
            q = q.filter(Order.user_id == user_id)

        return list((await db.scalars(q)).all())
