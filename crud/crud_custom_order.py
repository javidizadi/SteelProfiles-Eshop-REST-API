from typing import Any, Dict, List, Optional, Union

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from crud.base import CRUDBase
from models.custom_order import CustomOrder
from schemas.custom_order import CustomOrderCreate, CustomOrderUpdate


class CRUDCustomOrder(
    CRUDBase[CustomOrder, CustomOrderCreate, CustomOrderUpdate]
):
    async def get(
        self,
        db: AsyncSession,
        *,
        address_id: Any | None = None,
        user_id: Any | None = None,
        id: Any
    ) -> Optional[CustomOrder]:
        if address_id is not None or user_id is not None:
            q = select(CustomOrder.id).filter(CustomOrder.id == id)

            if address_id is not None:
                q = q.filter(CustomOrder.address_id == address_id)

            if user_id is not None:
                q = q.filter(CustomOrder.user_id == user_id)

            id = await db.scalar(q)

            if id is None:
                return None

        return await super().get(db, id=id)

    async def get_multi(
        self,
        db: AsyncSession,
        *,
        address_id: Any | None = None,
        user_id: Any | None = None,
        skip: int = 0,
        limit: int = 100
    ) -> List[CustomOrder]:
        q = select(CustomOrder).limit(limit).offset(skip)

        if address_id is not None:
            q = q.filter(CustomOrder.address_id == address_id)

        if user_id is not None:
            q = q.filter(CustomOrder.user_id == user_id)

        return list((await db.scalars(q)).all())

    async def create(
        self,
        db: AsyncSession,
        *,
        address_id: Any | None = None,
        user_id: Any,
        obj_in: CustomOrderCreate
    ) -> CustomOrder:
        obj = obj_in.model_dump()
        obj.update({"address_id": address_id, "user_id": user_id})
        obj_db = CustomOrder(**obj)
        db.add(obj_db)
        await db.commit()
        await db.refresh(obj_db)
        return obj_db

    async def update(
        self,
        db: AsyncSession,
        *,
        new_user_id: Any | None = None,
        new_address_id: Any | None = None,
        db_obj: CustomOrder,
        obj_in: Union[CustomOrderUpdate, Dict[str, Any]]
    ) -> CustomOrder:
        if isinstance(obj_in, CustomOrderUpdate):
            obj_in = obj_in.model_dump(exclude_unset=True)

        if new_user_id is not None:
            obj_in["user_id"] = new_user_id

        if new_address_id is not None:
            obj_in["address_id"] = new_address_id

        return await super().update(db=db, db_obj=db_obj, obj_in=obj_in)


custom_order = CRUDCustomOrder(CustomOrder)
