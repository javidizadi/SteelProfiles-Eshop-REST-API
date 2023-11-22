from typing import Any, Dict, List, Optional, Union

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from crud.base import CRUDBase
from models.order import Order
from models.order_item import OrderItem
from schemas.order_item import OrderItemCreate, OrderItemUpdate


class CRUDOrderItem(CRUDBase[OrderItem, OrderItemCreate, OrderItemUpdate]):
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
        self,
        db: AsyncSession,
        *,
        order_id: Any,
        product_id: Any,
        obj_in: OrderItemCreate
    ) -> OrderItem:
        obj = obj_in.model_dump()
        obj.update({"order_id": order_id, "product_id": product_id})
        obj_db = OrderItem(**obj)
        db.add(obj_db)
        await db.commit()
        await db.refresh(obj_db)
        return obj_db

    async def update(
        self,
        db: AsyncSession,
        *,
        order_id: Any | None = None,
        product_id: Any | None = None,
        db_obj: OrderItem,
        obj_in: Union[OrderItemUpdate, Dict[str, Any]]
    ) -> OrderItem:
        if isinstance(obj_in, OrderItemUpdate):
            obj_in = obj_in.model_dump(exclude_unset=True)

        if product_id is not None:
            obj_in["product_id"] = product_id

        if order_id is not None:
            obj_in["order_id"] = order_id

        return await super().update(db, db_obj=db_obj, obj_in=obj_in)


order_item = CRUDOrderItem(OrderItem)
