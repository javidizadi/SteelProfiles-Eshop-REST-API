from typing import Any, Dict, List, Optional, Union

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from crud.base import CRUDBase
from models.category import Category
from models.product import Product
from schemas.product import ProductCreate, ProductUpdate


class CRUDProduct(CRUDBase[Product, ProductCreate, ProductUpdate]):
    async def create(
        self,
        db: AsyncSession,
        *,
        category_id: Any | None = None,
        provider_id: Any | None = None,
        obj_in: ProductCreate
    ) -> Product:
        obj = obj_in.model_dump()

        if provider_id is not None:
            obj["provider_id"] = provider_id

        if category_id is not None:
            obj["category_id"] = category_id

        obj_db = Product(**obj)

        db.add(obj_db)
        await db.commit()
        await db.refresh(obj_db)
        return obj_db

    async def get(
        self, db: AsyncSession, *, active_fillter: bool = True, id: Any
    ) -> Optional[Product]:
        if active_fillter:
            id = await db.scalar(
                select(Product.id)
                .filter(Product.id == id)
                .filter(Product.is_active.__eq__(True))
            )
        return await super().get(db, id=id)

    async def get_multi(
        self,
        db: AsyncSession,
        *,
        active_fillter: bool = True,
        active_category_filtter: bool = False,
        provider_id: Any | None = None,
        category_id: Any | None = None,
        skip: int = 0,
        limit: int = 100
    ) -> List[Product]:
        q = select(Product).limit(limit).offset(skip)

        if category_id is not None:
            q = q.filter(Product.category_id == category_id)

        if provider_id is not None:
            q = q.filter(Product.provider_id == provider_id)

        if active_category_filtter:
            q = q.join(Category).filter(Category.is_active.__eq__(True))

        if active_fillter:
            q = q.filter(Product.is_active.__eq__(True))

        return list((await db.scalars(q)).all())

    async def update(
        self,
        db: AsyncSession,
        *,
        new_provider_id: Any | None = None,
        new_category_id: Any | None = None,
        db_obj: Product,
        obj_in: Union[ProductUpdate, Dict[str, Any]]
    ) -> Product:
        id_obj = dict()

        if new_provider_id is not None:
            id_obj.update({"provider_id": new_provider_id})

        if new_category_id is not None:
            id_obj.update({"category_id": new_category_id})

        if isinstance(obj_in, ProductUpdate):
            obj_update = obj_in.model_dump(exclude_unset=True)
            obj_update.update(id_obj)
            obj_in = obj_update
        else:
            obj_in.update(id_obj)

        return await super().update(db, db_obj=db_obj, obj_in=obj_in)


product = CRUDProduct(Product)
