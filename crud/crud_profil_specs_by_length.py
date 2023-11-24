from typing import Any, Dict, Optional, Union

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from crud.base import CRUDBase
from models.profil_specs import ProfilSpecByLength
from schemas.profil_specs_by_length import (ProfilSpecsByLengthCreate,
                                            ProfilSpecsByLengthUpdate)


class CRUDProfilSpecsByLength(
    CRUDBase[
        ProfilSpecByLength,
        ProfilSpecsByLengthCreate,
        ProfilSpecsByLengthUpdate,
    ]
):
    async def get_by_product_id(
        self, db: AsyncSession, *, product_id: Any
    ) -> Optional[ProfilSpecByLength]:
        q = select(ProfilSpecByLength.id).where(
            ProfilSpecByLength.product_id == product_id
        )
        id = await db.scalar(q)
        if not id:
            return None
        return await self.get(db=db, id=id)

    async def create(
        self,
        db: AsyncSession,
        *,
        product_id: Any | None = None,
        obj_in: ProfilSpecsByLengthCreate
    ) -> ProfilSpecByLength:
        obj = obj_in.model_dump()
        if product_id is not None:
            obj["product_id"] = product_id
        obj_db = ProfilSpecByLength(**obj)
        db.add(obj_db)
        await db.commit()
        await db.refresh(obj_db)
        return obj_db

    async def update(
        self,
        db: AsyncSession,
        *,
        db_obj: ProfilSpecByLength,
        new_product_id: Any | None = None,
        obj_in: Union[ProfilSpecsByLengthUpdate, Dict[str, Any]]
    ) -> ProfilSpecByLength:
        if new_product_id is not None:
            if isinstance(obj_in, ProfilSpecsByLengthUpdate):
                obj_in = obj_in.model_dump(exclude_unset=True)
            obj_in["product_id"] = new_product_id
        return await super().update(db, db_obj=db_obj, obj_in=obj_in)


profil_specs_by_length = CRUDProfilSpecsByLength(ProfilSpecByLength)
