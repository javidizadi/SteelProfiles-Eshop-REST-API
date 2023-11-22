from typing import Any, Dict, List, Optional, Union

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.sql import select

from crud.base import CRUDBase
from models.attachment import CustomOrderAttachment
from schemas.attachment import AttachmentCreate, AttachmentUpdate


class CRUDCustomOrderAttachment(
    CRUDBase[CustomOrderAttachment, AttachmentCreate, AttachmentUpdate]
):
    async def get(
        self, db: AsyncSession, *, custom_order_id: Any | None = None, id: Any
    ) -> Optional[CustomOrderAttachment]:
        if custom_order_id is not None:
            q = (
                select(CustomOrderAttachment.id)
                .filter(
                    CustomOrderAttachment.custom_order_id == custom_order_id
                )
                .filter(CustomOrderAttachment.id == id)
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
    ) -> List[CustomOrderAttachment]:
        q = select(CustomOrderAttachment).limit(limit).offset(skip)

        if custom_order_id is not None:
            q.filter(CustomOrderAttachment.custom_order_id == custom_order_id)

        return list((await db.scalars(q)).all())

    async def create(
        self,
        db: AsyncSession,
        *,
        custom_order_id: Any,
        obj_in: AttachmentCreate
    ) -> CustomOrderAttachment:
        obj = obj_in.model_dump()
        obj["custom_order_id"] = custom_order_id
        db_obj = CustomOrderAttachment(**obj)
        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def update(
        self,
        db: AsyncSession,
        *,
        custom_order_id: Any | None = None,
        db_obj: CustomOrderAttachment,
        obj_in: Union[AttachmentUpdate, Dict[str, Any]]
    ) -> CustomOrderAttachment:
        if isinstance(obj_in, AttachmentUpdate):
            obj_in = obj_in.model_dump(exclude_unset=True)

        if custom_order_id is not None:
            obj_in["custom_order_id"] = custom_order_id

        return await super().update(db, db_obj=db_obj, obj_in=obj_in)


custom_order_attachment = CRUDCustomOrderAttachment(CustomOrderAttachment)
