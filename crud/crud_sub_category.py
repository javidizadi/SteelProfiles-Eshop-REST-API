from sqlalchemy.ext.asyncio import AsyncSession

from crud.base import CRUDBase
from models.sub_category import SubCategory
from schemas.sub_category import SubCategoryCreate, SubCategoryUpdate


class CRUDSubCategory(
    CRUDBase[SubCategory, SubCategoryCreate, SubCategoryUpdate]
):
    async def create_for_category(
        self, db: AsyncSession, *, category_id: int, obj_in: SubCategoryCreate
    ) -> SubCategory:
        obj = obj_in.model_dump()
        obj["category_id"] = category_id
        obj_db = SubCategory(**obj)
        db.add(obj_db)
        await db.commit()
        await db.refresh(obj_db)
        return obj_db


sub_category = CRUDSubCategory(SubCategory)
