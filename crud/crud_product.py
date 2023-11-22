from typing import Any, Dict, List, Optional, Union

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from crud.base import CRUDBase
from models.product import Product
from models.sub_category import SubCategory
from schemas.product import ProductCreate, ProductUpdate


class CRUDProduct(CRUDBase[Product, ProductCreate, ProductUpdate]):
    async def create(
        self,
        db: AsyncSession,
        *,
        sub_category_id: Any | None = None,
        provider_id: Any | None = None,
        obj_in: ProductCreate
    ) -> Product:
        obj = obj_in.model_dump()

        if provider_id is not None:
            obj["provider_id"] = provider_id

        if sub_category_id is not None:
            obj["sub_category_id"] = sub_category_id

        obj_db = Product(**obj)

        db.add(obj_db)
        await db.commit()
        await db.refresh(obj_db)
        return obj_db

    async def get(
        self, db: AsyncSession, *, is_active_fillter: bool = False, id: Any
    ) -> Optional[Product]:
        if is_active_fillter:
            id = await db.scalar(
                select(Product.id)
                .filter(Product.id == id)
                .join(SubCategory)
                .filter(SubCategory.is_active.__eq__(True))
            )
        return await super().get(db, id=id)

    async def get_multi(
        self,
        db: AsyncSession,
        *,
        active_sub_category: bool = False,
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

        if active_sub_category:
            q = q.join(SubCategory).filter(SubCategory.is_active.__eq__(True))

        return list((await db.scalars(q)).all())

    async def update(
        self,
        db: AsyncSession,
        *,
        new_provider_id: Any | None = None,
        new_sub_category_id: Any | None = None,
        db_obj: Product,
        obj_in: Union[ProductUpdate, Dict[str, Any]]
    ) -> Product:
        id_obj = dict()

        if new_provider_id is not None:
            id_obj.update({"provider_id": new_provider_id})

        if new_sub_category_id is not None:
            id_obj.update({"sub_category_id": new_sub_category_id})

        if isinstance(obj_in, ProductUpdate):
            obj_update = obj_in.model_dump(exclude_unset=True)
            obj_update.update(id_obj)
            obj_in = obj_update
        else:
            obj_in.update(id_obj)

        return await super().update(db, db_obj=db_obj, obj_in=obj_in)


product = CRUDProduct(Product)
