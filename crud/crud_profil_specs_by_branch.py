from typing import Any, Dict, Optional, Union

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from crud.base import CRUDBase
from models.profil_specs import ProfilSpecByBranch
from schemas.profil_specs_by_branch import (ProfilSpecsByBranchCreate,
                                            ProfilSpecsByBranchUpdate)


class CRUDProfilSpecsByBranch(
    CRUDBase[
        ProfilSpecByBranch,
        ProfilSpecsByBranchCreate,
        ProfilSpecsByBranchUpdate,
    ]
):
    async def get_by_product_id(
        self, db: AsyncSession, *, product_id: Any
    ) -> Optional[ProfilSpecByBranch]:
        q = select(ProfilSpecByBranch.id).where(
            ProfilSpecByBranch.product_id == product_id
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
        obj_in: ProfilSpecsByBranchCreate
    ) -> ProfilSpecByBranch:
        obj = obj_in.model_dump()
        if product_id is not None:
            obj["product_id"] = product_id
        obj_db = ProfilSpecByBranch(**obj)
        db.add(obj_db)
        await db.commit()
        await db.refresh(obj_db)
        return obj_db

    async def update(
        self,
        db: AsyncSession,
        *,
        db_obj: ProfilSpecByBranch,
        new_product_id: Any | None = None,
        obj_in: Union[ProfilSpecsByBranchUpdate, Dict[str, Any]]
    ) -> ProfilSpecByBranch:
        if new_product_id is not None:
            if isinstance(obj_in, ProfilSpecsByBranchUpdate):
                obj_in = obj_in.model_dump(exclude_unset=True)
            obj_in["product_id"] = new_product_id
        return await super().update(db, db_obj=db_obj, obj_in=obj_in)


profil_specs_by_branch = CRUDProfilSpecsByBranch(ProfilSpecByBranch)
