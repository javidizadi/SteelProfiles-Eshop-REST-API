from typing import Any

from sqlalchemy.ext.asyncio import AsyncSession

from crud.base import CRUDBase
from models.sub_category import SubCategory
from schemas.sub_category import SubCategoryCreate, SubCategoryUpdate


class CRUDSubCategory(
    CRUDBase[SubCategory, SubCategoryCreate, SubCategoryUpdate]
):
    async def create(
        self,
        db: AsyncSession,
        *,
        category_id: Any | None = None,
        obj_in: SubCategoryCreate
    ) -> SubCategory:
        if category_id is not None:
            obj = obj_in.model_dump()
            obj["category_id"] = category_id
            obj_db = SubCategory(**obj)
            db.add(obj_db)
            await db.commit()
            await db.refresh(obj_db)
            return obj_db

        else:
            return await super().create(db, obj_in=obj_in)


sub_category = CRUDSubCategory(SubCategory)
