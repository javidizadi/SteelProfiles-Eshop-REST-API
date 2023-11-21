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

    async def get_by_user(
        self, db: AsyncSession, *, user_id: Any, id: Any
    ) -> Optional[Order]:
        result = await db.scalars(
            select(Order.id)
            .filter(Order.user_id == user_id)
            .filter(Order.id == id)
        )
        if not result.one_or_none():
            return None
        return await super().get(db, id=id)

    async def get_multi_by_user(
        self,
        db: AsyncSession,
        *,
        skip: int = 0,
        limit: int = 100,
        user_id: Any
    ) -> List[Order]:
        q = (
            select(Order)
            .where(Order.user_id == user_id)
            .offset(skip)
            .limit(limit)
        )
        result = await db.scalars(q)
        return list(result.all())
