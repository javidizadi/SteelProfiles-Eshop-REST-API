from typing import List

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.sql import select

from crud.base import CRUDBase
from models.attachment import CustomOrderAttachment
from schemas.attachment import AttachmentCreate, AttachmentUpdate


class CRUDCustomOrderAttachment(
    CRUDBase[CustomOrderAttachment, AttachmentCreate, AttachmentUpdate]
):
    async def create(
        self,
        db: AsyncSession,
        *,
        custom_order_id: int,
        obj_in: AttachmentCreate
    ) -> CustomOrderAttachment:
        obj_in_data = obj_in.model_dump()
        obj_in_data["custom_order_id"] = custom_order_id
        db_obj = CustomOrderAttachment(**obj_in_data)
        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def get_multi_by_custom_order(
        self,
        db: AsyncSession,
        *,
        custom_order_id: int,
        limit: int = 100,
        skip: int = 0
    ) -> List[CustomOrderAttachment]:
        result = await db.scalars(
            select(CustomOrderAttachment)
            .where(CustomOrderAttachment.custom_order_id == custom_order_id)
            .limit(limit)
            .offset(skip)
        )
        return list(result.all())

    async def change_custom_order(
        self,
        db: AsyncSession,
        *,
        db_obj: CustomOrderAttachment,
        new_custom_order_id: int
    ):
        # TODO: Complete after write all crud funcs
        pass


custom_order_attachment = CRUDCustomOrderAttachment(CustomOrderAttachment)
