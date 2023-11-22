from typing import Any, Dict, List, Optional, Union

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from crud.base import CRUDBase
from models.custom_order_item import CustomOrderItem
from schemas.custom_order_item import (CustomOrderItemCreate,
                                       CustomOrderItemUpdate)


class CRUDCustomOrderItem(
    CRUDBase[CustomOrderItem, CustomOrderItemCreate, CustomOrderItemUpdate]
):
    async def get(
        self, db: AsyncSession, *, custom_order_id: Any | None = None, id: Any
    ) -> Optional[CustomOrderItem]:
        if custom_order_item is not None:
            q = (
                select(CustomOrderItem.id)
                .filter(CustomOrderItem.custom_order_id == custom_order_id)
                .filter(CustomOrderItem.id == id)
            )

            id = await db.scalar(q)

            if id is None:
                return None

        return await super().get(db, id=id)

    async def get_multi(
        self,
        db: AsyncSession,
        *,
        custom_order_id: Any | None = None,
        skip: int = 0,
        limit: int = 100
    ) -> List[CustomOrderItem]:
        q = select(CustomOrderItem).limit(limit).offset(skip)

        if custom_order_id is not None:
            q = q.filter(CustomOrderItem.custom_order_id == custom_order_id)

        return list((await db.scalars(q)).all())

    async def create(
        self,
        db: AsyncSession,
        *,
        custom_order_id: Any,
        obj_in: CustomOrderItemCreate
    ) -> CustomOrderItem:
        obj = obj_in.model_dump()
        obj["custom_order_id"] = custom_order_id
        db_obj = CustomOrderItem(**obj)
        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def update(
        self,
        db: AsyncSession,
        *,
        new_custom_order_id: Any | None = None,
        db_obj: CustomOrderItem,
        obj_in: Union[CustomOrderItemUpdate, Dict[str, Any]]
    ) -> CustomOrderItem:
        if isinstance(obj_in, CustomOrderItemUpdate):
            obj_in = obj_in.model_dump(exclude_unset=True)

        if new_custom_order_id is not None:
            obj_in["custom_order_id"] = new_custom_order_id

        return await super().update(db=db, db_obj=db_obj, obj_in=obj_in)


custom_order_item = CRUDCustomOrderItem(CustomOrderItem)
