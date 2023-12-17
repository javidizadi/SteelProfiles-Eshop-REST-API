from typing import Any, Dict, Generic, List, Optional, TypeVar, Union

from pydantic import BaseModel
from sqlalchemy import insert, select
from sqlalchemy.ext.asyncio import AsyncSession

import schemas
from crud.base import CRUDBase
from models.order import Order
from models.order_item import OrderItem
from schemas.order_item import OrderItemCreate

T = TypeVar("T", bound=BaseModel)


# Update operation on OrderItem is not available
class CRUDOrderItem(CRUDBase[OrderItem, OrderItemCreate, T], Generic[T]):
    async def get(
        self, db: AsyncSession, *, order_id: Any | None = None, id: Any
    ) -> Optional[OrderItem]:
        if order_id is not None:
            q = (
                select(OrderItem)
                .filter(OrderItem.order_id == order_id)
                .filter(OrderItem.id == id)
            )

            order_item_id = db.scalar(q)

            if not order_id:
                return None

            return await super().get(db, id=order_item_id)

        return await super().get(db, id=id)

    async def get_multi(
        self,
        db: AsyncSession,
        *,
        user_id: Any | None = None,
        order_id: Any | None = None,
        product_id: Any | None = None,
        skip: int = 0,
        limit: int = 100
    ) -> List[OrderItem]:
        q = select(OrderItem).limit(limit).offset(skip)

        if user_id is not None:
            q = q.join(Order).filter(Order.user_id == user_id)

        if order_id is not None:
            q = q.filter(OrderItem.order_id == order_id)

        if product_id is not None:
            q = q.filter(OrderItem.product_id == product_id)

        return list((await db.scalars(q)).all())

    async def create(
        self, db: AsyncSession, *, obj_in: OrderItemCreate
    ) -> OrderItem:
        obj = obj_in.model_dump(exclude_unset=True)
        obj_db = OrderItem(**obj)
        db.add(obj_db)
        await db.commit()
        await db.refresh(obj_db)
        return obj_db

    async def create_multi(
        self, db: AsyncSession, *, obj_in: List[schemas.OrderItemCreate]
    ) -> List[OrderItem]:
        db_obj_list = [obj.model_dump(exclude_unset=True) for obj in obj_in]
        order_items = await db.scalars(
            insert(OrderItem).returning(OrderItem), db_obj_list
        )
        return list(order_items.all())

    async def update(
        self,
        db: AsyncSession,
        *,
        db_obj: OrderItem,
        obj_in: Union[T, Dict[str, Any]]
    ) -> OrderItem:
        raise NotImplementedError


order_item = CRUDOrderItem(OrderItem)
