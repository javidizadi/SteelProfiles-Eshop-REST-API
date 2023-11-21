from typing import Any, List

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from crud.base import CRUDBase
from models.product import Product
from models.sub_category import SubCategory
from schemas.product import ProductCreate, ProductUpdate


class CRUDProduct(CRUDBase[Product, ProductCreate, ProductUpdate]):
    async def get_multi(
        self,
        db: AsyncSession,
        *,
        is_active_fillter: bool = False,
        provider_id: Any | None = None,
        sub_category_id: Any | None = None,
        skip: int = 0,
        limit: int = 100
    ) -> List[Product]:
        q = select(Product).limit(limit).offset(skip)

        if sub_category_id is not None:
            q = q.filter(Product.sub_category_id == sub_category_id)

        if provider_id is not None:
            q = q.filter(Product.provider_id == provider_id)

        if is_active_fillter:
            q = q.join(SubCategory).filter(SubCategory.is_active.__eq__(True))

        return list((await db.scalars(q)).all())
