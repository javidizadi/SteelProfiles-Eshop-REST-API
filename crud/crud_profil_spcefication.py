from typing import Any, Dict, Optional, Union

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from models.profil_specification import ProfilSpec
from schemas.profil_specification import (ProfileSpecificationCreate,
                                          ProfileSpecificationUpdate)

from .base import CRUDBase


class CRUDProfilSpcefication(
    CRUDBase[
        ProfilSpec, ProfileSpecificationCreate, ProfileSpecificationUpdate
    ]
):
    async def get_by_product_id(
        self, db: AsyncSession, *, product_id: Any
    ) -> Optional[ProfilSpec]:
        q = select(ProfilSpec.id).where(ProfilSpec.product_id == product_id)
        id = await db.scalar(q)
        if id is None:
            return None
        return await super().get(db, id=id)

    async def create(
        self,
        db: AsyncSession,
        *,
        product_id: Any | None = None,
        obj_in: ProfileSpecificationCreate
    ) -> ProfilSpec:
        if product_id is not None:
            obj = obj_in.model_dump()
            obj["product_id"] = product_id
            obj_db = ProfilSpec(**obj)
            db.add(obj_db)
            await db.commit()
            await db.refresh(obj_db)
            return obj_db
        else:
            return await super().create(db=db, obj_in=obj_in)

    async def update(
        self,
        db: AsyncSession,
        *,
        product_id: Any | None = None,
        db_obj: ProfilSpec,
        obj_in: Union[ProfileSpecificationUpdate, Dict[str, Any]]
    ) -> ProfilSpec:
        if product_id is not None:
            if isinstance(obj_in, ProfileSpecificationUpdate):
                obj_in = obj_in.model_dump()

            obj_in.update({"product_id": product_id})

        return await super().update(db, db_obj=db_obj, obj_in=obj_in)


profil_specification = CRUDProfilSpcefication(ProfilSpec)
